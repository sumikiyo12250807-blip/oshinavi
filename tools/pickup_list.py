# -*- coding: utf-8 -*-
"""記事を「1本ずつ足して、公演が終わったら下ろす」形で並べる（2026-11-09 新設）。

🆕2026-12-25 すちこ「コンサートとか公演が終わるまで載せててもよくない？ チケット発売終わりまでじゃなく」
＝受付が終わっても、公演の最後の日までは載せる（11/8 の「受付が終わったら下ろす」は失効）。
最後の日＝見る id のカードの date のいちばん遅い日。台帳の last_show に残す＝カードが先に消えても分かる。

すちこ 11/8夜「記事を一日３本づつくらいたしていくの」「終わったらさげてよ」「記事の順番は発売日順にして」
＝週1の号の差し替えは失効。記事1本＝1ページ（pickup/a/<slug>.html・11/8号の組のページもそのまま1本として数える）。

台帳＝tools/pickup_articles.json（記事ごとに 載せた日・見るエントリid・数える受付の発売日の下限）
やること：
  1. 記事ごとに、見る id の枠のうち「まだ買える受付」を数える（売り切れの印・締切が過ぎた枠は数えない。
     締切が出ていない枠＝発売日と締切が同じ日の枠は、画面と同じく発売日の翌日まで）
  2. 公演の最後の日が過ぎた記事は一覧から下ろす（ページのファイルは消さない＝Xから来た人が404にならない）
  3. index.html の記事欄＝新しい記事3本＋「記事の一覧」ボタン／pickup/index.html＝載っている記事の全部
     並び＝載せた日の新しい順・同じ日の中は発売日時の早い順（台帳の並び）

使い方: python tools/pickup_list.py            # 下見（書かない）
        python tools/pickup_list.py --apply    # index.html の記事欄と pickup/index.html を書き直す
"""
import datetime, html as H, io, json, os, re, subprocess, sys, time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
REG = 'tools/pickup_articles.json'
TOP_N = 3


def load_events():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    return json.JSONDecoder().raw_decode(s[i:])[0]


def alive_until(t, today, frm):
    """その枠が今日まだ買えるなら、いつまで（YYYY-MM-DD）。買えないなら None"""
    if t.get('soldout'):
        return None
    sd, d = t.get('startDate') or '', t.get('date') or ''
    if frm and sd < frm:
        return None
    if not d:
        return None
    if sd and sd == d and '〜' not in (t.get('type') or ''):
        last = (datetime.date.fromisoformat(sd) + datetime.timedelta(days=1)).isoformat()
        return last if today <= last else None
    return d if d >= today else None


def status(arts, E, today):
    by = {e.get('id'): e for e in E}
    out = []
    for a in arts:
        best, n, missing = None, 0, []
        show = a.get('last_show') or ''
        seen = ''
        for w in a['watch']:
            e = by.get(w)
            if not e:
                missing.append(w)
                continue
            seen = max(seen, e.get('date') or '')
            for t in e.get('tickets') or []:
                u = alive_until(t, today, a.get('from'))
                if u:
                    n += 1
                    best = max(best or u, u)
        # カードが全部残っている時は今の日付が正（延期・短縮も映る）。1枚でも消えていたら台帳の日付とくらべて遅いほう
        show = max(show, seen) if missing else (seen or show)
        out.append(dict(a, live=n, until=best, missing=missing, last_show=show, on=bool(n) or show >= today))
    return out


def item(a, href):
    ls = ''.join(f'\n    <span class="pk-i-line">{x}</span>' for x in a['lines'])
    return (f'  <a class="pk-item" href="{href}" target="_blank" rel="noopener">\n'
            f'    <span class="pk-i-name">{H.escape(a["name"])}</span>{ls}\n  </a>')


# 2026-12-14 すちこ「記事が増えて来たから、名前で検索できるようにして」＝一覧の中だけを探す軽い窓
#  アーティスト名・公演名・会場・日付の行の文字で探す。全角/半角・カタカナ/ひらがな・大文字/小文字・空白の揺れを拾う
SEARCH_CSS = """    .pickup .pk-sbox { margin: 10px 0 16px; padding: 12px; border-radius: 14px; background: linear-gradient(135deg, rgba(224,64,251,.28), rgba(0,229,255,.18)); border: 2px solid var(--accent); box-shadow: 0 0 18px rgba(224,64,251,.35); }
    .pickup .pk-slabel { display: block; font-size: 15px; font-weight: 900; color: #fff; margin: 0 0 8px 2px; letter-spacing: .03em; }
    .pickup .pk-search { display: block; width: 100%; box-sizing: border-box; padding: 13px 14px 13px 42px; font-size: 16px; font-weight: 700; color: #111; background: #fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%23e040fb' stroke-width='3' stroke-linecap='round'%3E%3Ccircle cx='10' cy='10' r='6.5'/%3E%3Cpath d='M15 15l6 6'/%3E%3C/svg%3E") no-repeat 12px center; border: none; border-radius: 10px; }
    .pickup .pk-search::placeholder { color: #8a6a95; font-weight: 700; }
    .pickup .pk-search:focus { outline: 3px solid #fff; outline-offset: 2px; }
    .pickup .pk-none { display: none; padding: 14px 2px; font-size: 14.5px; }
    .pickup a.pk-item.pk-hide { display: none; }
    .pickup .pk-none + a.pk-item { border-top: 1px solid var(--border); }"""

SEARCH_JS = """<script>
(function () {
  var box = document.getElementById('pkSearch');
  if (!box) return;
  var items = Array.prototype.slice.call(document.querySelectorAll('.pickup a.pk-item'));
  var none = document.getElementById('pkNone');
  function norm(s) {
    s = (s || '').normalize('NFKC').toLowerCase();
    s = s.replace(/[\\u30a1-\\u30f6]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0x60); });
    return s.replace(/[\\s・･\\-‐－—―〜~（）()「」『』【】、。,.!！?？'"’”]/g, '');
  }
  var keys = items.map(function (a) { return norm(a.textContent); });
  box.addEventListener('input', function () {
    var q = norm(box.value), n = 0;
    items.forEach(function (a, i) {
      var hit = !q || keys[i].indexOf(q) >= 0;
      a.classList.toggle('pk-hide', !hit);
      if (hit) n++;
    });
    none.style.display = n ? 'none' : 'block';
  });
})();
</script>"""


ITEM_CSS = """    .pickup a.pk-item { display: block; padding: 14px 2px; border-bottom: 1px solid var(--border); text-decoration: none; color: var(--text); transition: .2s; }
    .pickup .pk-sub + a.pk-item { border-top: 1px solid var(--border); }
    .pickup a.pk-item:hover, .pickup a.pk-item:focus-visible { background: rgba(224,64,251,.08); }
    .pickup .pk-i-name { display: block; font-size: 17px; font-weight: 900; color: var(--accent); text-decoration: underline; text-underline-offset: 4px; margin-bottom: 4px; }
    .pickup .pk-i-line { display: block; font-size: 14.5px; line-height: 1.75; text-decoration: underline; text-decoration-color: rgba(255,255,255,.25); text-underline-offset: 4px; }
    .pickup .pk-i-line b { color: var(--accent2); font-weight: 800; font-size: 13px; }"""


def top_section(live):
    items = '\n'.join(item(a, a['href']) for a in live[:TOP_N])
    return f"""<section class="pickup" id="pickup">
  <style>
    /* 11/9〜 記事は1本ずつ足して、公演が終わったら下ろす（tools/pickup_list.py が書く） */
    .pickup a.pk-more {{ text-align: center; text-decoration: none; margin-top: 14px; }}
    .pickup a.pk-more::after {{ content: ' →'; }}
{ITEM_CSS}
  </style>
  <span class="pk-label">📖 ピックアップ記事</span>
  <p class="pk-sub">公演が終わるまで載せている記事よ（新しい順）</p>
{items}
  <a class="pk-more" href="pickup/index.html" target="_blank" rel="noopener">記事の一覧（{len(live)}本）</a>
</section>"""


def list_page(live):
    tpl = io.open('pickup/2026-11-08/index.html', encoding='utf-8').read()
    head = tpl[:tpl.index('<body>')]
    desc = '公演が終わるまで載せている OSHINAVI の記事の一覧（新しい順）'
    head = re.sub(r'<title>.*?</title>', '<title>ピックアップ記事の一覧 - OSHINAVI</title>', head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + desc, head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + desc, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>ピックアップ記事の一覧', head)
    head = head.replace('https://oshinavi.jp/pickup/2026-11-08/', 'https://oshinavi.jp/pickup/')
    head = head.replace('.pickup .pk-h2 + a.pk-item', '.pickup .pk-sub + a.pk-item')
    head = head.replace('../../css/', '../css/')   # 型は1段深い場所にある＝色のファイルの道を合わせる
    # 一覧は pickup/index.html にある＝記事 pickup/a/x.html へは「a/x.html」（「../a/」だと /a/x.html＝404・2026-11-15 すちこ「小野リサの記事が開かない」）
    items = '\n'.join(item(a, a['href'][len('pickup/'):] if a['href'].startswith('pickup/') else a['href'])
                      for a in live)
    items = items.replace(' target="_blank" rel="noopener"', '')
    return head + f"""<body>

<header>
  <a href="../index.html" class="logo">OSHINAVI</a>
  <a href="../index.html" class="nav-back">← チケット・イベント一覧へ</a>
</header>

<main class="wrap">
<article class="pickup" id="pickup">
  <span class="pk-label">📖 ピックアップ記事</span>
  <h1 class="pk-title">ピックアップ記事の一覧</h1>
  <p class="pk-sub">公演が終わるまで載せている記事よ（新しい順）</p>
  <style>
{SEARCH_CSS}
  </style>
  <div class="pk-sbox">
    <label class="pk-slabel" for="pkSearch">🔎 推しの名前で記事を探す</label>
    <input type="search" id="pkSearch" class="pk-search" placeholder="アーティスト・公演名・会場" autocomplete="off">
  </div>
  <p class="pk-none" id="pkNone">その名前の記事は、いま載っていないわ。</p>
{items}
  <a class="pk-tail" href="../index.html?status=urgent">他にも気になるアーティストがチケット発売しているわよ。<span class="pk-go">今週発売を見る →</span></a>
</article>
</main>
{SEARCH_JS}
</body>
</html>
"""


def main():
    apply = '--apply' in sys.argv
    today = datetime.date.today().isoformat()
    R = json.load(io.open(REG, encoding='utf-8'))
    arts = R['articles']
    st = status(arts, load_events(), today)
    # 載せた日の新しい順（同じ日の中は台帳の並び＝発売日時の早い順）
    order = sorted(range(len(st)), key=lambda k: (st[k]['added'], -k), reverse=True)
    live = [st[k] for k in order if st[k]['on']]
    down = [st[k] for k in order if not st[k]['on']]
    for a in live:
        print(f"載せる {a['added']} {a['name']}｜買える受付 {a['live']}・いちばん遅い締切 {a['until']}・公演の最後の日 {a['last_show']}"
              + (f"｜⚠ 台帳の id が無い {a['missing']}" if a['missing'] else ''))
    for a in down:
        print(f"下ろす {a['added']} {a['name']}｜公演の最後の日 {a['last_show'] or '不明'}" + (f"｜⚠ 台帳の id が無い {a['missing']}" if a['missing'] else ''))
    print(f'載せる {len(live)} / 下ろす {len(down)}')
    if not apply:
        return
    for k, a in enumerate(st):
        if a['last_show']:
            arts[k]['last_show'] = a['last_show']
        if a['on']:
            arts[k].pop('down', None)
        elif not arts[k].get('down'):
            arts[k]['down'] = today
    io.open(REG, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pickup_nav import add_nav  # 上の帯を常に上に・右下に「上に戻る」矢印（2026-11-19）
    io.open('pickup/index.html', 'w', encoding='utf-8').write(add_nav(list_page(live)))
    os.makedirs('tmp/pickup_list', exist_ok=True)
    io.open('tmp/pickup_list/section.html', 'w', encoding='utf-8').write(top_section(live))
    r = subprocess.run([sys.executable, 'tools/apply_pickup.py', 'tmp/pickup_list/section.html'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace',
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    print('apply_pickup rc', r.returncode, r.stdout[-800:], r.stderr[-500:])
    # ヘッダーの「今週のピックアップ」は記事の一覧へ（文字はそのまま）
    b = io.open('index.html', 'rb').read()
    b2 = re.sub(rb'<a href="pickup/[0-9-]+/index\.html" target="_blank" rel="noopener">',
                b'<a href="pickup/index.html" target="_blank" rel="noopener">', b)
    if b2 != b:
        io.open('index.html', 'wb').write(b2)
    print('ヘッダーのリンク', b2.count(b'<a href="pickup/index.html" target="_blank" rel="noopener">'), '本',
          '改行二重化', b'\r\r\n' in b2)
    sys.exit(r.returncode)


if __name__ == '__main__':
    main()
