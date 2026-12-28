# -*- coding: utf-8 -*-
"""e+ (イープラス) 発売前ハーベスター（段階1: 一覧カード収集＋DB突合）
使い方:
  python tools/eplus_harvest.py cards j-pop 1 3     # j-popジャンルのp1〜p3のカードを収集→tmp/eplus_cards.json
既存DBのartist名と突合し in_db フラグを付ける。
"""
import urllib.request, re, json, sys, time, datetime, unicodedata, os
import html as H

# 出力をリダイレクトすると Windows では stdout が cp932 になり、進捗に混ぜている絵文字（⚠️等）で
# UnicodeEncodeError を出して**ビルドの途中で落ちる**（2026-08-30 に実際に落ちた）。
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

UA = {'User-Agent': 'Mozilla/5.0'}

_HALF_KANA_RE = re.compile(r'[｡-ﾟ]+')


def fix_half_kana(s):
    """e+は名前や会場に半角カナを返すことがある（アンジェラ･アキ／ナオト･インティライミ の半角中黒、
    ｽﾞ等）。OSHINAVI既存は全角なので**半角カナの連続だけ** NFKC で全角化する。
    全角ラテンや（）／〜には触らない＝最小限（ぴあ側 norm_fw との違い）。
    2026-07-30 の目視で発覚（既存 id77/3016/3019/3031/3053/3082/3100/3103 が半角中黒）。
    """
    if not isinstance(s, str) or not s:
        return s
    return _HALF_KANA_RE.sub(lambda m: unicodedata.normalize('NFKC', m.group(0)), s)


def fetch(url, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            return urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
        except Exception as e:
            last = e
            time.sleep(1.5 * (i + 1))
    raise last


def parse_kouen(html):
    """一覧HTMLから公演カード(base_eid, perf_url, date, title, status)を出現順に抽出"""
    out = []
    for url, seg in re.findall(r'ticket-item--kouen"\s+href="([^"]+)">(.*?)</a>', html, re.S):
        base = re.search(r'/sf/detail/(\d+)', url)
        st = re.search(r'ticket-status__item[^>]*>([^<]+)<', seg)
        t = re.search(r'ticket-item__title">(.*?)</h3>', seg, re.S)
        title = re.sub(r'<[^>]+>', ' ', t.group(1)) if t else ''
        title = re.sub(r'\s+', ' ', H.unescape(title)).strip()
        yy = re.search(r'__yyyy">([^<]+)</span><span[^>]*__mmdd">([^<]+)<', seg)
        date = (yy.group(1) + yy.group(2)) if yy else ''
        out.append({'eid': base.group(1) if base else '',
                    'url': ('https://eplus.jp' + url) if url.startswith('/') else url,
                    'date': date,
                    'title': title,
                    'status': (st.group(1).strip() if st else '')})
    return out


def load_db_artists():
    h = open('index.html', encoding='utf-8').read()
    m = re.search(r'const EVENTS\s*=\s*(\[.*?\]);', h, re.S)
    arr = json.loads(m.group(1))

    def norm(s):
        return re.sub(r'\s+', '', (s or '')).lower()
    names = set()
    eplus_ids = set()
    for e in arr:
        names.add(norm(e.get('artist')))
        names.add(norm(e.get('name')))
        ep = (e.get('links') or {}).get('eplus') or ''
        for mid in re.findall(r'/sf/detail/(\d+)', ep):
            eplus_ids.add(mid)
    return names, eplus_ids, norm


def parse_cards(html):
    """一覧HTMLからカード(id, artist, desc)を出現順に抽出"""
    out = []
    for m in re.finditer(r'block-card-ticket__trigger"\s+href="[^"]*?/sf/detail/(\d+)"(.*?)card-inner__license', html, re.S):
        eid = m.group(1)
        seg = m.group(2)
        t = re.search(r'card-inner__title[^>]*>([^<]+)<', seg)
        d = re.search(r'card-inner__text[^>]*>([^<]*)<', seg)
        out.append({'eid': eid,
                    'artist': (t.group(1).strip() if t else ''),
                    'desc': (d.group(1).strip() if d else '')})
    return out


# 🚨 2026-07-21 に書いた日付がハードコードされたまま1週間動いていなかった。
# その間「締切済み(ed < TODAY)」の判定が7/21基準のままで、7/22〜の締切枠を
# 「まだ買える」と誤判定して取り込んでいた（2026-07-28 LINDBERGで発覚＝
# 〜7/24締切の抽選プレオーダー4枠が生き枠として出てきた）。実日付を使う。
TODAY = datetime.date.today()

_WD = ('月', '火', '水', '木', '金', '土', '日')


def jp_date(iso):
    """2026-10-23 → 2026年10月23日(金)。dateLabel はテンプレ準拠の日本語形で出す
    （memory: feedback_entry_template_standard）。ISO のまま出すと画面が英数字になる
    ＝2026-07-28 LINDBERG の refresh で発覚。"""
    d = datetime.date.fromisoformat(iso)
    return f'{d.year}年{d.month}月{d.day}日({_WD[d.weekday()]})'


def md(iso):
    """公演日バッジのM/D。**翌年以降の公演には令和略記「R{N}年 」を付ける**。

    ぴあ側 build_pia_entries.era()/mdbadge() と同じ規則。e+側の md() は年を捨てており、
    2027公演のバッジが「1/23公演」になって来年公演が今年に見えていた
    （2026-07-29 茉ひる id3102＝実際は2027-01-23）。[[feedback_r9_year_notation]]"""
    y = int(iso[:4])
    e = f'R{y - 2018}年 ' if y > datetime.date.today().year else ''
    return f'{e}{int(iso[5:7])}/{int(iso[8:10])}'


def multi_time_dates(shows):
    """同じ公演日に開演時刻が2つ以上ある日付の集合。

    従来は「全公演数 > 日付の種類数」というツアー全体の判定だったので、1日だけ昼夜がある
    ツアーでも全枠に昼/夜が付いた。時刻を入れるのは**その日だけ**でよい
    （[[feedback_same_day_show_time_badge]]「こういったものだけ」）。"""
    by_date = {}
    for s in shows:
        by_date.setdefault(s['iso'], set()).add(s.get('time') or '')
    return {d for d, ts in by_date.items() if len([t for t in ts if t]) >= 2}


def sesslab(r, multi_dates, same_day_deadline=False):
    """公演descriptorの末尾。**時刻を入れるのは次の2つの場合だけ**。

    ①同日・時間違いの複数公演がある日（[[feedback_same_day_show_time_badge]]）
      「昼公演/夜公演」だけだと画面に同じ表記が2つ並んで見分けられない
      （2026-07-23 BENI id3047 ユーザー指摘）→「（神奈川県 11/1 15:00公演）」の形にする。
    ②🆕**受付の締切が公演当日にある枠**（2026-08-30 ユーザー指示）
      例＝梶原岳人and中澤まさともトークショー in 同志社＝一般発売の締切が **10/25 14:00**、開演は **15:00**。
      締切の時刻だけ見ても「何時のイベントか」が分からない＝当日まで買える枠は開演時刻とセットで出す。
      ユーザー「**この場合時間を入れてちょうだい　こういう場合だけ公演時間を入れる**」

    🚨 renderCardの発売時刻抽出は「最後の閉じ括弧より後ろ」を見る前提なので、
    （…公演）の中に時刻を入れても発売時刻の表示は壊れない。"""
    if (r['iso'] in multi_dates or same_day_deadline) and r.get('time'):
        return f" {r['time']}公演"
    return '公演'


def short_pref(p):
    """県名を短い形に（「東京都」→「東京」「大阪府」→「大阪」「神奈川県」→「神奈川」「京都府」→「京都」・北海道はそのまま）。
    🆕2026-10-18 すちこ「A」＝e+ の JSON-LD は都府県付きで来ることがあり、ほかの売り場（短い形）とそろっていなかった（約1,200件）。"""
    p = (p or '').strip()
    return _PREF_LONG.get(p, p)


_PREF_SHORT = ('青森 岩手 宮城 秋田 山形 福島 茨城 栃木 群馬 埼玉 千葉 東京 神奈川 新潟 富山 石川 福井 山梨 長野 岐阜 静岡 愛知 '
               '三重 滋賀 京都 大阪 兵庫 奈良 和歌山 鳥取 島根 岡山 広島 山口 徳島 香川 愛媛 高知 福岡 佐賀 長崎 熊本 大分 宮崎 '
               '鹿児島 沖縄').split()
# 「東京都」「京都府」「大阪府」…→短い形（「京都」はそのまま＝末尾の「都」を落とさない）
_PREF_LONG = {s + ('都' if s == '東京' else '府' if s in ('京都', '大阪') else '県'): s for s in _PREF_SHORT}


def parse_ld(html):
    """JSON-LD Event blob群 → [{name,date(YYYY-MM-DD),venue,pref}]（公演日/会場ごと）"""
    evs = []
    for blob in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            d = json.loads(blob)
        except Exception:
            continue
        items = d if isinstance(d, list) else [d]
        for it in items:
            if not isinstance(it, dict) or it.get('@type') != 'Event':
                continue
            sd = (it.get('startDate') or '')[:10]
            loc = it.get('location') or {}
            venue = loc.get('name') if isinstance(loc, dict) else ''
            pref = ''
            if isinstance(loc, dict):
                pref = ((loc.get('address') or {}).get('addressRegion') or '') if isinstance(loc.get('address'), dict) else ''
                pref = short_pref(pref)
            full = (it.get('startDate') or '')
            tm = full[11:16] if 'T' in full else ''
            evs.append({'name': H.unescape(it.get('name') or '').strip(),
                        'date': sd, 'time': tm, 'venue': H.unescape(venue or '').strip(),
                        'pref': pref, 'url': (it.get('url') or '').strip()})
    # 公演日時+会場でユニーク化（昼夜を潰さない）
    uniq = {}
    for e in evs:
        uniq[(e['date'], e['time'], e['venue'])] = e
    return list(uniq.values())


def eplus_artists(html):
    """個別ページのアーティストへのリンク（/sf/word/<id>「VAMPIRE ROSE チケット」）から出演者を読む（2026-10-26 抜き打ち
    ＝ 38981「VAMPIRE ROSE定期公演ワンマン」・33528「ONSENSE ONSENSE …」＝一覧の見出しを出演者にしていた）。
    「男性ダンスボーカルグループ」のような分類のリンクは「チケット」が付かないので拾わない。"""
    out = []
    for m in re.finditer(r'<a[^>]+href="/sf/word/\d+"[^>]*>(.*?)</a>', html or '', re.S):
        t = H.unescape(re.sub(r'<[^>]+>|\s+', ' ', m.group(1))).strip()
        mm = re.fullmatch(r'(.+?)\s*チケット', t)
        if mm and mm.group(1) not in out:
            out.append(mm.group(1).strip())
    return out


# 🆕2026-12-28 抜き打ち 42958「PARTY PARTY／(出演者は一部変更となる場合がございます。)」・72782（TIGET）＝注意書きの行を出演者の名前にしていた
NOTE_RE = re.compile(r'変更(?:と|に)?な(?:る|り)|変更する(?:こと|場合)|予めご了承|あらかじめご了承|出演者は.*(?:変更|未定)')


def eplus_cast(html):
    """出演者の欄（🆕2026-11-04・11/2 抜き打ち 44749 Retro Page＝対バン5組が落ちた）。
    ① アーティストのリンク（eplus_artists）② ページの <dt>出演</dt> 欄（eplus_fill_performers.performers）。
    ②が①の名前を**全部含んで、もっと多い**時だけ②を使う＝リンクの名前を落とさない・演劇で別の欄を拾う型（9/12 に8件中3件）を避ける。
    ①が空で②だけある時は②が5組までなら使う（それより多いと説明文を拾った恐れ）。"""
    links = eplus_artists(html)
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from eplus_fill_performers import performers as _perf
        dt = _perf(html or '')
    except Exception:
        dt = []
    # 🆕2026-11-25 抜き打ち 40005 横浜ヤングカーニバル＝「=BAND=」「=DJ=」の見出しの行が名前に混ざり、
    #   「GASOLINE (四日市)」「SHIGERU (SLAP of CEMETERY)」の括弧で長さの決まり（16字）を超えて、14組を全部捨てていた
    #   ＝見出しの行は外す・長さは末尾の括弧（出身地・所属）を外して数える
    dt = [x for x in dt if not re.fullmatch(r'[=＝]*\s*[A-Za-z]{1,8}\s*[=＝]+', x)]
    # 🆕2026-11-29 抜き打ち 44842＝「アルカラ / ABSTRACT MASH [ツーマンライブ]」の公演の形の注記が最後の名前にくっつく＝外す
    dt = [re.sub(r'\s*[\[［【][^\]］】]*(ライブ|マン|LIVE|Live|公演|対バン)[^\]］】]*[\]］】]\s*$', '', x) for x in dt]
    dt = [x for x in dt if x and not NOTE_RE.search(x)]
    links = [x for x in links if not NOTE_RE.search(x)]
    _bare = lambda x: re.sub(r'\s*[(（][^()（）]*[)）]\s*$', '', x)
    _k = lambda s: re.sub(r'[\s　]', '', s or '').lower()
    # 楽器の札付きの並び（「キクチタケシ(vo,pf)／Arrow(cho)／植木栄(g)」＝バンドのメンバー表）は使わない＝リンクのまま
    if dt and sum(1 for x in dt if re.search(r'[(（][A-Za-z.,/&\s]{1,12}[)）]\s*$', x)) * 2 >= len(dt):
        return links
    if links:
        dk = [_k(x) for x in dt]
        if len(dt) > len(links) and all(any(_k(a) in d or d in _k(a) for d in dk) for a in links):
            return dt
        return links
    if 1 <= len(dt) <= 5:
        return dt
    # 🆕2026-11-20 54987（新喜劇 16組）＝短い名前だけが並ぶ時は30組まで使う（説明文なら長い行や「。」が混ざる）
    #   （英字だけの名前は長くなる＝「SCREAMiNG MUMMY CAT」19字＝英字と空白・記号だけなら24字まで）
    if len(dt) <= 30 and all((len(_bare(x)) <= 16 or (len(_bare(x)) <= 24 and re.fullmatch(r'[ -~]+', _bare(x))))
                             and '。' not in x for x in dt):
        return dt
    return []


def main_url(rows, tickets):
    """links.eplus（下の「e+ で見る」ボタン）の飛び先。🆕2026-11-04 抜き打ち 21218 山本達彦＝いちばん早い行が**配信**のページで、
    会場の公演ではないページを指していた。会場（県）のある行で、枠の url にもなっているものを先に選ぶ。無ければ今までどおり1行目"""
    turls = {t.get('url') for t in tickets or []}
    for cond in (lambda r: r.get('pref') and r['url'] in turls, lambda r: r.get('pref'), lambda r: r['url'] in turls):
        for r in rows:
            if cond(r):
                return r['url']
    return rows[0]['url']


def count_options(html):
    return len(re.findall(r'<option[^>]*>[^<]*20\d\d[^<]*</option>', html))


_DEAD = ('予定枚数終了', '受付終了', '販売終了', '完売', '受付は終了')
_PERIOD = re.compile(r'受付期間:(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)(\d{1,2}):(\d{2})'
                     r'～(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)(\d{1,2}):(\d{2})')


def _window_from(header_text, status):
    """受付期間テキスト → 枠dict。締切が過去 or 売り切れ/終了なら None。"""
    m = _PERIOD.search(header_text)
    if not m:
        return None
    g = m.groups()
    sd = datetime.date(int(g[0]), int(g[1]), int(g[2]))
    ed = datetime.date(int(g[5]), int(g[6]), int(g[7]))
    if ed < TODAY or status == 'ended':
        return None
    s = header_text
    kind = '抽選' if '抽選' in s[:8] else ('先着' if '先着' in s[:8] else '')
    label = re.sub(r'受付期間.*', '', s).strip()
    label = re.sub(r'[★☆◇◆■◎●▲△▼▽※]', '', label)          # 装飾記号除去
    label = re.sub(r'(先着|抽選)\s*(先着|抽選)', r'\1', label)   # 「先着 先着」重複除去
    label = re.sub(r'\s+', '', label).strip() or (kind + '一般発売')
    return {'kind': kind, 'label': label, 'sd': sd, 'status': status,
            'st': f'{int(g[3])}:{g[4]}', 'ed': ed, 'et': f'{int(g[8])}:{g[9]}'}


def _flat(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', H.unescape(x))).strip()


def parse_windows(html):
    """販売枠 [{kind,label,sd,st,ed,et,status}]。**売り切れ/受付終了の枠は返さない**。

    🚨 旧版は `block-ticket__header` の中だけを読んでいた。ところが e+ は販売状態
    （「予定枚数終了」「受付終了」）を **header の外**＝section本体に書く。
    そのため受付期間だけを見て「11/4まで買える」と判断し、**売り切れ枠を生存登録していた**
    （2026-07-29 REBECCA id3052＝実ページは「受付期間:…～2026/11/4(水)18:00 予定枚数終了」。
    reconcile_eplus が死枠と正しく出したのに refresh が生き枠として書き戻し、
    両者が食い違って発覚）。[[project_eplus_harvester_bug_and_qc]]の欠陥Bの本修正。

    判定は `<section class="block-ticket">` 単位で状態spanを読む＝reconcile_eplus.parse_blocks
    と同じ規則にして、ハーベスタと検証ゲートの見解が割れないようにする。"""
    out = []
    secs = [s for s in re.split(r'(?=<section class="block-ticket">)', html)
            if s.startswith('<section class="block-ticket">')]
    if not secs:
        # section形式で取れないページは状態不明。枠を全部捨てると取りこぼすので拾い、
        # status='unknown' を付けて reconcile_eplus 側の照合に委ねる。
        for inner in re.findall(r'block-ticket__header[^>]*>(.*?)</header>', html, re.S):
            w = _window_from(_flat(inner), 'unknown')
            if w:
                out.append(w)
        return out
    for sec in secs:
        body = sec.split('</section>', 1)[0]
        span = re.search(r'<span class="ticket-status__item[^"]*">([^<]+)</span>', body)
        stxt = span.group(1) if span else ''
        if any(w in stxt for w in _DEAD):
            status = 'ended'
        elif '受付中' in stxt:
            status = 'open'
        elif '受付前' in stxt:
            status = 'before'
        else:
            status = 'unknown'
        hm_ = re.search(r'block-ticket__header[^>]*>(.*?)</header>', body, re.S)
        w = _window_from(_flat(hm_.group(1) if hm_ else body), status)
        if w:
            out.append(w)
    return out


def sibling_show_urls(html, name, fetch_fn, sleep=0.4):
    """同じアーティストの**全公演の -P URL** を返す（e+ の公開APIを使う）。

    🚨 JSON-LD は多公演ツアーでも一部の公演しか持たず、`/sf/word/` のHTMLも**先頭5公演しか出さない**
    （残りは「もっと見る」でJS）。この2つだけで作ると**ツアーの大半が落ちる**
    ＝2026-08-30実測で35件中12件・約50公演の取りこぼし（黒蜜15公演中2件しか登録できていなかった）。
    詳しくは tools/eplus_word_koen.py のドキュメント。
    """
    wid = re.search(r'/sf/word/(\d+)', html or '')
    if not wid:
        return []
    try:
        import importlib.util as _il
        _sp = _il.spec_from_file_location('ewk', 'tools/eplus_word_koen.py')
        _m = _il.module_from_spec(_sp)
        _sp.loader.exec_module(_m)
        recs = _m.koen_by_word(wid.group(1), sleep=sleep)
    except Exception as e:
        sys.stderr.write('  ! word API 失敗 ' + str(e)[:60] + chr(10))
        return []
    urls = []
    for r in recs:
        u = (r.get('koen_detail_url_pc') or '').split('?')[0]
        if not u:
            continue
        if u.startswith('/'):
            u = 'https://eplus.jp' + u
        if u not in urls:
            urls.append(u)
    return urls


def artist_key(title):
    t = re.sub(r'^[\s　]*(先着|抽選)[\s　]+', '', title).strip()
    t = re.split(r'ワンマンツアー|ワンマンライブ|LIVE TOUR|Concert Tour|Billboard Live|THE LIVE|BIRTHDAY|[<「（(【]', t)[0]
    # 🚨2026-09-12 修正＝旧版はここで「最初のスペースまで」で切っていた。
    #   英字名が全滅（a flood of circle→「a」／YOU SOCK FESTIVAL→「YOU」／Project U.D.M→「Project」）し、
    #   しかもこの鍵でグループ分けするので、頭の1語が同じ別公演が1エントリに混ざる恐れがあった。
    #   memory: project_eplus_harvester_bug_and_qc（2026-09-06発覚）
    #   ⚠️出演者欄から自動で名前を作る案は 2026-09-12 に試して**8件中3件しか正解と合わなかった**
    #   （演劇ページで別の欄を拾う／メンバー名を楽器つきで拾う／対バンの片方を落とす）。採用しない。
    t = re.sub(r'[\s　]+', ' ', t).strip()
    return t or re.sub(r'^[\s　]*(先着|抽選)[\s　]+', '', title).strip()


def main():
    cmd = sys.argv[1]
    if cmd == 'build':
        src = sys.argv[3] if len(sys.argv) > 3 else 'tmp/eplus_live_cand.json'
        cands = json.load(open(src, encoding='utf-8'))
        # DB突合（ローマ字/カナ差も拾うため部分一致blob）
        hh = open('index.html', encoding='utf-8').read()
        mm = re.search(r'const EVENTS\s*=\s*(\[.*?\]);', hh, re.S)
        dbarr = json.loads(mm.group(1))

        def nz(s):
            return re.sub(r'\s+', '', (s or '')).lower()
        dbblob = ' | '.join(nz(e.get('artist')) + ' ' + nz(e.get('name')) for e in dbarr)
        # 🚨重複判定は eid（e+の公演ID）で行う。アーティスト名の部分一致で落とすと
        # 「同じ人の別公演」も「名前が他エントリに含まれるだけの別物」も丸ごと消える
        # （2026-09-05に36候補→2件まで落ちた＝サーカス/wacci/シンギュラリティ等）。
        # ぴあ側は2026-08-17に同じ理由でeventCd判定へ直してある。旧挙動は --name-dedup。
        dbids = set(re.findall(r'/sf/detail/(\d+)', hh))
        name_dedup = '--name-dedup' in sys.argv
        groups, skipped_id, warn_name = {}, [], []
        for c in cands:
            # 🆕11/20 --include-registered＝載っている e+ の枠を今のページから作り直す時（tmp/x1120/e_rebuild20.py）は外さない
            if c['eid'] in dbids and '--include-registered' not in sys.argv:
                skipped_id.append(c)
                continue  # DB重複（同じe+公演IDが既に載っている）
            ak = artist_key(c['title'])
            if nz(ak) and nz(ak) in dbblob:
                if name_dedup:
                    continue
                warn_name.append(c)
            groups.setdefault(ak, []).append(c)
        nnew = sum(len(v) for v in groups.values())
        print(f'候補 {len(cands)}件 → 登録済みeid {len(skipped_id)}件を除外 → 新規 {nnew}件 / {len(groups)}組')
        if warn_name:
            print(f'  ℹ️ 名前がDBにある{len(warn_name)}件も残した（同名別公演の可能性・投入前に突合）')
        # md() はモジュール直下の令和略記つき版を使う（旧ローカル定義は年を捨てていた）

        def card_iso(cd):
            m = re.match(r'(\d{4})/(\d{1,2})/(\d{1,2})', cd or '')
            return f'{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}' if m else ''

        entries = []
        nid = int(sys.argv[2])  # 開始id
        page_cache = {}
        def to_date(iso):
            y, mo, d = iso.split('-'); return datetime.date(int(y), int(mo), int(d))

        for akey, members in groups.items():
            # JSON-LDの全公演を公演源に（各公演の-P個別URL付き）。base-idごとに1回だけ処理
            rows = []          # {iso,time,venue,pref,url,w,sess,name}
            for eid in dict.fromkeys(c['eid'] for c in members):
                if eid not in page_cache:
                    try:
                        page_cache[eid] = fetch(f"https://eplus.jp/sf/detail/{eid}")
                    except Exception as e:
                        print(f"  !! {eid} fetch失敗 {e}"); page_cache[eid] = ''
                    time.sleep(0.4)
                h = page_cache[eid]
                if not h:
                    continue
                ld = parse_ld(h)
                allw = parse_windows(h)
                if not ld or not allw:
                    continue
                nopt = count_options(h)
                if nopt > len(ld):
                    print(f'  ⚠️ {akey} {eid}: option{nopt} > JSON-LD{len(ld)} 取りこぼしの可能性')
                # 🚨🚨 アーティストページ(/sf/word/)から**同じ公演名の他公演**を拾って足す（2026-08-30 新設）。
                # JSON-LD は多公演ツアーだと一部しか持たないので、これが無いと
                # 「5公演のツアーが1公演だけ登録される」（NoGoD で実害・ユーザーが発見）。
                base_names = {(e.get('name') or '').strip() for e in ld if e.get('name')}
                for su in sibling_show_urls(h, None, fetch):
                    if su in page_cache:
                        continue
                    try:
                        sh = fetch(su)
                    except Exception:
                        sh = ''
                    page_cache[su] = sh
                    time.sleep(0.4)
                    if not sh:
                        continue
                    for sev in parse_ld(sh):
                        nm = (sev.get('name') or '').strip()
                        if not nm or nm not in base_names:
                            continue        # 別イベント＝このエントリの領分ではない
                        if not any(x.get('date') == sev.get('date') and x.get('time') == sev.get('time')
                                   for x in ld):
                            sev['url'] = sev.get('url') or su
                            ld.append(sev)
                            print(f'      ＋他公演を回収: {sev.get("date")} {sev.get("venue") or ""}')
                for ev in ld:
                    if not ev['date']:
                        continue
                    D = to_date(ev['date'])
                    url = ev['url'] or f"https://eplus.jp/sf/detail/{eid}"
                    # 🚨🚨 窓は**その公演の -P ページ**から取る（2026-08-30 修正）。
                    # 旧版は base ページの窓を全部集めて「締切がいちばん遅いもの」を選んでいた。
                    # 多公演が1つの base に載るページ（Billboard Live 等）では**別公演の締切を掴む**。
                    # 実害＝中村佳穂 2933580002：10/11・10/12・10/14 の3公演とも締切が
                    # 2026-10-14 になっていた（実際は 10/4・10/5・10/7）。
                    # -P ページを個別に読めば1公演1枠で確定する（refresh 側は元からこの形）。
                    pw = allw
                    own_page = False   # その公演の -P ページから窓を取れたか
                    if url != f"https://eplus.jp/sf/detail/{eid}":
                        if url not in page_cache:
                            try:
                                page_cache[url] = fetch(url)
                            except Exception:
                                page_cache[url] = ''
                            time.sleep(0.4)
                        if page_cache[url]:
                            _pw = parse_windows(page_cache[url])
                            if _pw:
                                pw = _pw; own_page = True
                    # 🚨🚨2026-08-31 修正＝**その公演の -P ページを読めたときは日付で絞らない**。
                    #   -P ページの窓はその公演のものだけなので、絞る必要がない。
                    #   旧版は「締切が公演日の70日前〜3日後」で絞っており、**締切が早く閉じる
                    #   抽選プレオーダーが範囲外で捨てられていた**（gate_eplus_slots が検出）。
                    #   実害＝6049 上田タカヒロ(12/10公演・抽選の締切9/11)／6060 13.3g／
                    #   6068 二見颯一(11/15公演・抽選の締切9/4＝2日足りず脱落)。
                    #   base ページに落ちたとき(own_page=False)だけは、別公演の窓を掴まないよう従来の絞りを残す。
                    if own_page:
                        near = list(pw)
                    else:
                        near = [w for w in pw
                                if D - datetime.timedelta(70) <= w['ed'] <= D + datetime.timedelta(3)]
                    if not near:
                        continue
                    # 🚨🚨 その公演の窓は**全部**載せる（2026-08-30 修正）。
                    # 旧版は max(ed) で「締切がいちばん遅い1枠」だけ採っていたので、
                    # **抽選プレオーダーと先着一般が両方ある公演で、片方が消えていた**。
                    # 実害＝TOKIWA FES 2026（10/18 常磐大学）＝抽選プレオーダー(9/26 12:00〜10/1 18:00)が
                    # 丸ごと落ちて、先着一般発売しか載っていなかった。ユーザーが画面で発見。
                    # memory: feedback_tickets_all_expand / feedback_capture_all_deadlines_on_add
                    sess = '昼' if (ev['time'] and ev['time'] < '16:00') else ('夜' if ev['time'] else '')
                    for w in sorted(near, key=lambda x: (x['sd'], x['ed'])):
                        if w['ed'] < TODAY:
                            continue  # 締切済＝もう買えない
                        rows.append({'iso': ev['date'], 'time': ev['time'], 'venue': ev['venue'],
                                     'pref': ev['pref'], 'url': url, 'w': w, 'sess': sess,
                                     'name': ev['name']})
            if not rows:
                print(f'  △ {akey}: 発売前公演なし → スキップ'); continue
            # 不完全JSON-LD(都道府県空)の重複行を除去。
            # 🚨2026-08-31 修正＝**配信チケットを巻き込んでいた**。
            #   配信は会場が無いので pref が空になるのが正常。旧版は「同じ公演日に県つきの行が
            #   あれば県なしの行を捨てる」だったので、**同日の会場公演があると配信枠が丸ごと消えた**
            #   （二見颯一&青山新 11/22 の配信＋アーカイブ。gate_eplus_slots が検出）。
            #   → 捨てるのは「同じ公演(日+時刻)」または「同じURL」に県つきの行がある時だけにする。
            _pk = {(r['iso'], r['time']) for r in rows if r['pref']}
            _pu = {r['url'] for r in rows if r['pref']}
            rows = [r for r in rows
                    if r['pref'] or ((r['iso'], r['time']) not in _pk and r['url'] not in _pu)]
            # 公演(日+セッション)で重複排除。会場/都道府県のある方を優先（同一公演が複数券種ページに出るため）
            byshow = {}
            for r in rows:
                # 🚨キーに窓を含める＝同じ公演の「抽選」と「一般」が1つに潰れないようにする（2026-08-30）
                # 🚨2026-08-31 修正＝キーは「昼/夜」でなく**実際の開演時刻**。
                #   Billboard Live は 17:30 と 20:30 の2ステージ＝どちらも「夜」になり、
                #   同じキーで潰れて **2ndステージが丸ごと消えていた**
                #   （清春・ブギ連・鈴木茂で gate_eplus_slots が検出）。
                key = (r['iso'], r['time'] or r['sess'], r['w']['label'], str(r['w']['sd']), str(r['w']['ed']))
                cur = byshow.get(key)
                if cur is None or ((r['venue'] and not cur['venue']) or (r['pref'] and not cur['pref'])):
                    byshow[key] = r
            rows = sorted(byshow.values(), key=lambda x: (x['iso'], x['time']))

            def clean_name(n):
                n = re.sub(r'\s*[<（(]\s*(昼|夜)公演\s*[>）)]', '', n)
                n = re.sub(r'\s+', ' ', n).strip()
                # 🆕2026-10-26 e+ の JSON-LD の name は「出演者名＋公演名」で、公演名の頭にも出演者名があると
                #   「ONSENSE ONSENSE 1st Anniversary LIVE」と二重になる（33528・抜き打ち）＝1つ外す
                a = (akey or '').strip()
                if len(a) >= 2 and n.startswith(a + ' ' + a):
                    n = n[len(a) + 1:]
                return n
            name = clean_name(min((r['name'] for r in rows if r['name']), key=len, default=akey))
            uniq_venues = list(dict.fromkeys(r['venue'] for r in rows if r['venue']))
            prefs = list(dict.fromkeys(r['pref'] for r in rows if r['pref']))
            dates = [r['iso'] for r in rows]
            d0, d1 = min(dates), max(dates)
            edate = d1
            single_venue = len(uniq_venues) <= 1
            multi_session = multi_time_dates(rows)
            if single_venue:
                pref = prefs[0] if prefs else '全国'
                venue = uniq_venues[0] if uniq_venues else ''
                dlabel = (f"{jp_date(d0)} {pref} {venue}" if d0 == d1
                          else f"{jp_date(d0)}〜{jp_date(d1)} {pref} {venue}")
            else:
                # 【ユーザー確定 2026-08-03】〜4県は県名を列挙、5県以上だけ「全国」。
                # ぴあ側(build_pia_entries.PREF_ENUM_MAX)と同じ規則。e+側だけ2県でも
                # 「全国」にしていた＝エリアで絞る人に見つけてもらえない（2026-08-31 修正）。
                pref = ('・'.join(prefs) if 2 <= len(prefs) <= 4
                        else (prefs[0] if len(prefs) == 1 else '全国'))
                venue = '全国ツアー（' + '／'.join(uniq_venues) + '）'
                dlabel = f"{jp_date(d0)}〜{jp_date(d1)} 全国ツアー"
            # チケット＝公演ごと（個別URL付与）
            tickets = []
            for r in rows:
                w = r['w']; kind = w['kind'] or '先着'
                # 🚨枠名は**実ページの券種名**を使う（2026-08-30 修正）。
                # 旧版は kind+'一般発売' の決め打ちで、「抽選 プレオーダー受付」が
                # 「抽選一般発売」という**実在しない文言**になっていた（refresh 側は元から label 採用）。
                wlabel = re.sub(r'\s+', '', w['label']) or (kind + '一般発売')
                # 締切が公演当日＝開演時刻を併記する（上の sesslab ②）
                same_day = (str(w['ed']) == r['iso'])
                scope = f"{r['pref']} {md(r['iso'])}{sesslab(r, multi_session, same_day)}"
                if w['sd'] >= TODAY:  # 発売前＋本日発売(今日開始)＝発売日表示・startDate付与／過去開始=受付中(締切表示)
                    typ = f"{wlabel}（{scope}）{w['sd'].month}/{w['sd'].day} {w['st']}発売"
                else:                 # 発売中
                    typ = f"{wlabel}（{scope}）〜{w['ed'].month}/{w['ed'].day} {w['et']}"
                tk = {'type': typ, 'date': str(w['ed']), 'url': r['url']}
                if w['sd'] >= TODAY:  # 今日開始含む発売前はstartDate付与(本日発売)／過去開始は販売中形(startDate無)
                    tk['startDate'] = str(w['sd'])
                tickets.append(tk)
            for _t in tickets:  # 表示テキストは出口で半角カナを全角化
                _t['type'] = fix_half_kana(_t['type'])
            # 🆕2026-10-26 出演者の欄＝ページのアーティストのリンク（全員）。読めない時だけ一覧の見出し（今までどおり）
            # 🆕2026-11-04 リンクより「出演」欄が多く、リンクの名前を全部含む時は「出演」欄（eplus_cast・11/2 44749 の対バン落ち）
            _arts = []
            for _eid in dict.fromkeys(c['eid'] for c in members):
                for _a in eplus_cast(page_cache.get(_eid) or ''):
                    if _a not in _arts:
                        _arts.append(_a)
            entries.append({
                'id': nid, 'artist': fix_half_kana('／'.join(_arts) if _arts else akey), 'name': fix_half_kana(name), 'date': edate,
                'dateLabel': fix_half_kana(dlabel), 'venue': fix_half_kana(venue), 'prefecture': pref,
                'genre': 'new', 'price': None,
                'links': {'rakuten': None, 'lawson': None, 'pia': None,
                          'eplus': main_url(rows, tickets), 'amazon': None},
                'tickets': tickets, 'verified': True, 'verifiedAt': str(TODAY)})
            print(f'  ○ id{nid} {akey} | 公演{len(rows)}(会場{len(uniq_venues)}) 枠{len(tickets)} | {d0}〜{d1}')
            nid += 1
        json.dump(entries, open('tmp/eplus_built.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'=== {len(entries)}エントリ生成 → tmp/eplus_built.json ===')
        return
    if cmd == 'refresh':
        # 投入済みのgenre:new e+エントリを、番号(id)据え置きのまま「買える公演を網羅」で現物更新
        def to_date(iso):
            y, mo, d = iso.split('-'); return datetime.date(int(y), int(mo), int(d))

        # md() はモジュール直下の令和略記つき版を使う（旧ローカル定義は年を捨てていた）
        # index.html は CRLF。newline='' 無しで読み書きすると全行 LF 化し、sort_guard が
        # 「並び順ロジックを書き換えた」と誤ブロックする（memory: feedback_index_html_crlf_preserve）
        h = open('index.html', encoding='utf-8', newline='').read()
        m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', h, re.S)
        EVENTS = json.loads(m.group(2))
        cache, changed = {}, 0
        # --ids 2194,2195 を付けたエントリは genre に関係なく対象にする
        # （振り分け済みのツアーを e+ 側の実態で育て直す用。2026-07-28 LINDBERG で追加）
        only_ids = set()
        if '--ids' in sys.argv:
            only_ids = {int(x) for x in sys.argv[sys.argv.index('--ids') + 1].split(',') if x.strip()}
        # 対象＝genre:new または id3012-3035（振り分け後のe+純エントリ。玉置3011は混在なので除外）
        for e in EVENTS:
            if only_ids:
                if e.get('id') not in only_ids:
                    continue
            elif e.get('genre') != 'new' and not (3012 <= e.get('id', 0) <= 3035):
                continue
            urls = [(e.get('links') or {}).get('eplus') or ''] + [t.get('url', '') for t in e.get('tickets', [])]
            eids = list(dict.fromkeys(mm.group(1) for u in urls for mm in [re.search(r'/sf/detail/(\d+)', u)] if mm))
            if not eids:
                continue
            # 1) base群のJSON-LDから全公演を集める（各公演の-P URL付き）
            shows = {}
            for eid in eids:
                if eid not in cache:
                    try:
                        cache[eid] = fetch(f"https://eplus.jp/sf/detail/{eid}")
                    except Exception:
                        cache[eid] = ''
                    time.sleep(0.4)
                hh = cache[eid]
                if not hh:
                    continue
                for ev in parse_ld(hh):
                    if not ev['date']:
                        continue
                    sess = '昼' if (ev['time'] and ev['time'] < '16:00') else ('夜' if ev['time'] else '')
                    # 同上＝時刻で分ける（昼/夜だと Billboard Live の2ステージが潰れる）
                    key = (ev['date'], ev['time'] or sess)
                    if key not in shows or (ev['venue'] and not shows[key]['venue']):
                        shows[key] = {'iso': ev['date'], 'time': ev['time'], 'venue': ev['venue'],
                                      'pref': ev['pref'], 'sess': sess,
                                      'url': ev['url'] or f"https://eplus.jp/sf/detail/{eid}"}
            # 2) 各公演の-Pページを直接叩き、その公演の「買える枠」を1つ残らず拾う
            rows = []
            for sh in shows.values():
                pu = sh['url']
                if pu not in cache:
                    try:
                        cache[pu] = fetch(pu)
                    except Exception:
                        cache[pu] = ''
                    time.sleep(0.4)
                ph = cache[pu]
                if not ph:
                    continue
                for w in parse_windows(ph):
                    if w['ed'] < TODAY:
                        continue  # 締切済＝買えない
                    rows.append({**sh, 'w': w})
            if not rows:
                # 買える窓がゼロ＝削除候補。黙って continue すると「変化なし＝健全」に見え、
                # すでに載っている死枠がそのまま残る（2026-07-29 REBECCA/米倉利紀で発覚）。
                print(f"  ⚠️ id{e['id']} {e.get('artist')}: 買える窓ゼロ（全枠 受付終了/予定枚数終了）＝削除候補")
                continue
            uniq_shows = sorted(shows.values(), key=lambda x: (x['iso'], x['time']))
            uniq_venues = list(dict.fromkeys(s['venue'] for s in uniq_shows if s['venue']))
            prefs = list(dict.fromkeys(s['pref'] for s in uniq_shows if s['pref']))
            dates = [s['iso'] for s in uniq_shows]
            d0, d1 = min(dates), max(dates)
            multi_session = multi_time_dates(uniq_shows)
            rows = sorted(rows, key=lambda x: (x['iso'], x['time'], x['w']['sd']))
            if len(uniq_venues) <= 1:
                pref = prefs[0] if prefs else '全国'
                venue = uniq_venues[0] if uniq_venues else e['venue']
                dlabel = (f"{jp_date(d0)} {pref} {venue}" if d0 == d1
                          else f"{jp_date(d0)}〜{jp_date(d1)} {pref} {venue}")
            else:
                # 【ユーザー確定 2026-08-03】〜4県は県名を列挙、5県以上だけ「全国」。
                # ぴあ側(build_pia_entries.PREF_ENUM_MAX)と同じ規則。e+側だけ2県でも
                # 「全国」にしていた＝エリアで絞る人に見つけてもらえない（2026-08-31 修正）。
                pref = ('・'.join(prefs) if 2 <= len(prefs) <= 4
                        else (prefs[0] if len(prefs) == 1 else '全国'))
                venue = '全国ツアー（' + '／'.join(uniq_venues) + '）'
                dlabel = f"{jp_date(d0)}〜{jp_date(d1)} 全国ツアー"
            tickets = []
            seen_t = set()
            for r in rows:
                w = r['w']
                wlabel = re.sub(r'\s+', '', w['label']) or (w['kind'] or '先着') + '一般発売'
                same_day = (str(w['ed']) == r['iso'])   # 締切が公演当日＝開演時刻を併記
                scope = f"{r['pref']} {md(r['iso'])}{sesslab(r, multi_session, same_day)}"
                if w['sd'] >= TODAY:  # 発売前＋本日発売(今日開始)＝発売日表示／過去開始=受付中(締切)
                    typ = f"{wlabel}（{scope}）{w['sd'].month}/{w['sd'].day} {w['st']}発売"
                else:                 # 発売中
                    typ = f"{wlabel}（{scope}）〜{w['ed'].month}/{w['ed'].day} {w['et']}"
                k = (typ, r['url'])
                if k in seen_t:
                    continue
                seen_t.add(k)
                tk = {'type': typ, 'date': str(w['ed']), 'url': r['url']}
                if w['sd'] >= TODAY:  # 今日開始含む発売前はstartDate付与／過去開始は販売中形
                    tk['startDate'] = str(w['sd'])
                tickets.append(tk)
            before = [t['type'] for t in e['tickets']]
            after = [t['type'] for t in tickets]
            if after != before:
                changed += 1
                print(f"  id{e['id']} {e.get('artist')}: 枠{len(before)}→{len(after)}")
                for t in tickets:
                    mark = '  ＋' if t['type'] not in before else '   '
                    print(f"{mark} {t['type']}")
            for _t in tickets:  # 表示テキストは出口で半角カナを全角化（e+は半角中黒を返す）
                _t['type'] = fix_half_kana(_t['type'])
            e['tickets'] = tickets
            e['venue'] = fix_half_kana(venue)
            e['prefecture'] = pref
            e['dateLabel'] = fix_half_kana(dlabel)
            e['date'] = d1
            e['links']['eplus'] = main_url(rows, tickets)
        if 'apply' in sys.argv:
            # index.html は CRLF。json.dumps は \n を吐くので元の改行に戻してから書く。
            # newline='' 無し／replace漏れのどちらでも全行LF化し sort_guard が誤ブロックする
            # （memory: feedback_index_html_crlf_preserve・inject_built.py と同じ書き方に揃えた）
            NL = '\r\n' if '\r\n' in h else '\n'
            bak = f'index.html.bak_{datetime.date.today():%m%d}_eplus_refresh'
            open(bak, 'w', encoding='utf-8', newline='').write(h)
            new = json.dumps(EVENTS, ensure_ascii=False, indent=2).replace('\n', NL)
            with open('index.html', 'w', encoding='utf-8', newline='') as f:
                f.write(h[:m.start()] + m.group(1) + new + m.group(3) + h[m.end():])
            print(f'  (backup {bak})')
            print(f'=== refresh適用：{changed}エントリ更新（id据え置き）===')
        else:
            print(f'=== [ドライラン] {changed}エントリが変化。書込むなら refresh apply ===')
        return
    if cmd == 'presale':
        # python eplus_harvest.py presale j-pop <p_start> <p_end> [need]
        genre = sys.argv[2]
        p0 = int(sys.argv[3]); p1 = int(sys.argv[4])
        need = int(sys.argv[5]) if len(sys.argv) > 5 else 60
        status_filter = sys.argv[6] if len(sys.argv) > 6 else '受付前'
        names, eplus_ids, norm = load_db_artists()
        found = {}   # base_eid -> card
        for p in range(p0, p1 + 1):
            url = f'https://eplus.jp/sf/live/{genre}' + ('' if p == 1 else f'/p{p}')
            try:
                html = fetch(url)
            except Exception as e:
                print(f'p{p} ERR {e}'); continue
            cards = parse_kouen(html)
            # 券種で選考しない＝その status の全カードを拾う（[[feedback_capture_all_not_select]]）
            pre = [c for c in cards if c['status'] == status_filter]
            for c in pre:
                if c['eid'] in found:
                    continue
                c['in_db'] = (c['eid'] in eplus_ids) or (norm(c['title']) in names)
                found[c['eid']] = c
            newn = sum(1 for c in found.values() if not c['in_db'])
            print(f"p{p}: {len(cards)}枚 受付前{len(pre)} | 累計uniq受付前 {len(found)} (DB未収録 {newn})")
            time.sleep(0.6)
            if newn >= need:
                print('  → 目標到達'); break
        cand = [c for c in found.values() if not c['in_db']]
        json.dump(cand, open('tmp/eplus_presale.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print(f'=== 受付前(発売前) DB未収録 {len(cand)}件 → tmp/eplus_presale.json ===')
        for c in cand:
            print(f"  {c['eid']} | {c['date']} | {c['title'][:50]}")
        return
    if cmd == 'cards':
        genre = sys.argv[2]
        p0 = int(sys.argv[3]); p1 = int(sys.argv[4])
        names, eplus_ids, norm = load_db_artists()
        allcards = []
        seen = set()
        for p in range(p0, p1 + 1):
            url = f'https://eplus.jp/sf/live/{genre}' + ('' if p == 1 else f'/p{p}')
            try:
                html = fetch(url)
            except Exception as e:
                print(f'p{p} ERR {e}'); continue
            cards = parse_cards(html)
            for c in cards:
                if c['eid'] in seen:
                    continue
                seen.add(c['eid'])
                c['in_db'] = (c['eid'] in eplus_ids) or (norm(c['artist']) in names)
                allcards.append(c)
            print(f'p{p}: {len(cards)}枚 (累計uniq {len(allcards)})')
            time.sleep(0.3)
        json.dump(allcards, open('tmp/eplus_cards.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        new = [c for c in allcards if not c['in_db']]
        print(f'=== 合計 {len(allcards)}件 / DB未収録(新規候補) {len(new)}件 → tmp/eplus_cards.json ===')
        for c in new[:60]:
            print(f"  {c['eid']} | {c['artist']} | {c['desc'][:40]}")


if __name__ == '__main__':
    main()
