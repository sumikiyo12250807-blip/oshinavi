# -*- coding: utf-8 -*-
"""ぴあの「売っている枠」を3日に1回見直す番人（2026-10-09 新設・ユーザー「発売から２日おきに見に行って確認すればいいかも」
🆕2026-10-10 ユーザー「３日に１回でいいよ」＝2日で一周だとぴあに当てる量が多い（429で開けなくなる）ので3組・3日で一周に変えた）。

  python tools/pia_soldout_sweep.py                 # 今日の組を照合して下見（書かない）→ logs/pia_sweep_YYYY-MM-DD.md
  python tools/pia_soldout_sweep.py --apply         # 売り切れの印を付ける
  python tools/pia_soldout_sweep.py --group 0|1|2   # 組を指定（既定＝今日の日付で自動・3日で一周）
  python tools/pia_soldout_sweep.py --ids 1,2       # id を指定
  python tools/pia_soldout_sweep.py --asof 2026-12-24 --apply --resume  # 抜けた日の分を取り返す（その日に見るはずだった組・記録はその日の名前）

## なぜ要るか
ぴあだけ、登録済みの枠が売り切れたかを定期的に見ていなかった（TIGET・livePocket・ZAIKO・FANY・楽天は毎朝全件）。
2026-10-09 の抜き打ちで、ぴあが「予定枚数終了」なのに OSHINAVI は「買える」のまま（3324 立川立飛歌舞伎・
29835 AGESTOCK の木村柾哉／都の回）が見つかった＝誰かが見に行くまでずっと残る。

## やること
1. 振り分け済み・ぴあの枠が売っている（発売済み・印なし・締切が今日以降）エントリのうち、🆕枠の発売日から3日目・6日目・9日目…に
   当たるものだけ（毎日回す）。発売日が残っていない枠しか無いエントリは id で3組に分けて今日の組だけ（＝due_today）
2. `reconcile_pia.py --ids` で照合 → STALE（登録の枠がぴあの買える枠に無い）と MISSING（ぴあにあって登録に無い）を拾う
3. STALE の枠は、ぴあのページを全券種で読み（pia_tickets.py --all --json）、同じ県・同じ公演日の券種が
   「予定枚数終了・完売・売切」なら **soldout の印**を付ける（消さない＝[[feedback_soldout_keep_visible]]）。
   それ以外（受付終了・抽選受付終了・読めない）は触らずに報告
4. MISSING は id を報告に出す（取り直しは heal_stale_deadlines --ids → 足し算で当てる）
🚨ぴあは1本ずつ（429）。ほかのぴあの道具と同時に回さない。
🆕2026-10-11 ユーザー「うん、昼間に回して」＝**昼のpushの直後〜17時**に回す（夜22:30〜は、夜のpushのあとPCが落ちて2晩とも空振り）。
  python tools/pia_soldout_sweep.py --apply --resume  # 途中経過は150件ごとにログへ・止まったら同じコマンドで続きから（tmp/pia_sweep_state_<日>.json）
"""
import datetime, io, json, os, re, subprocess, sys, unicodedata

ROOT = 'C:/Users/user/oshinavi/'
os.chdir(ROOT)
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')
SOLD = re.compile(r'(予定枚数|完売|売り?切)')
PERF = re.compile(r'（([^（）]*?)\s*(R9年\s*)?(\d{1,2})/(\d{1,2})(?:〜(?:R9年\s*)?(\d{1,2})/(\d{1,2}))?[^（）]*公演）')


def load():
    text = io.open('index.html', encoding='utf-8', newline='').read()
    m = re.search(r'const\s+EVENTS\s*=\s*(\[)', text)
    st = m.start(1)
    E, end = json.JSONDecoder().raw_decode(text, st)
    return text, st, end, E


def save(text, st, end, E):
    compact = text[st:st + 3].startswith('[\r\n{') or text[st:st + 3].startswith('[\n{')
    body = ('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in E) + '\n]') if compact else json.dumps(E, ensure_ascii=False, indent=2)
    if '\r\n' in text[st:st + 3000]:
        body = body.replace('\r\n', '\n').replace('\n', '\r\n')
    io.open('index.html', 'wb').write((text[:st] + body + text[end:]).encode('utf-8'))


def live_pia(e, today):
    out = []
    for t in e.get('tickets') or []:
        u = t.get('url') or (e.get('links') or {}).get('pia') or ''
        if 'pia.jp' not in u or t.get('soldout') or (t.get('date') or '') < today:
            continue
        if t.get('startDate') and t['startDate'] > today:
            continue
        out.append(t)
    return out


def presale_only_pia(e, today):
    """ぴあの枠が「発売前（startDate が明日以降）」だけで、売っている枠が無い（live_pia が空）"""
    pre = [t for t in e.get('tickets') or []
           if 'pia.jp' in (t.get('url') or (e.get('links') or {}).get('pia') or '') and not t.get('soldout')
           and t.get('startDate') and t['startDate'] > today]
    return bool(pre) and not live_pia(e, today)


LEDGER = '.claude/state/pia_start_ledger.json'


def update_ledger(E, today):
    """🆕2026-10-11夜 ユーザー「これからは残しておいた方が良くない？」＝発売日の控え帳。
    ヒールで枠を取り直すと startDate が消える（売っている枠の約7割に発売日が無かった）ので、見えているうちに id ごとに写しておく。
    sd＝見たことのある発売日／first＝初めて控えた日（legacy＝控え帳を作った日にもう居た＝発売日は分からない）。
    発売前に登録した枠は前日までに必ず startDate を持っているので、毎日1回ここを通せば取りこぼさない。"""
    L = json.load(io.open(LEDGER, encoding='utf-8')) if os.path.exists(LEDGER) else {}
    seed = not L
    for e in E:
        if e.get('genre') == 'new':
            continue
        sds = {t['startDate'] for t in e.get('tickets') or []
               if t.get('startDate') and 'pia.jp' in (t.get('url') or (e.get('links') or {}).get('pia') or '')}
        has_pia = any('pia.jp' in (t.get('url') or (e.get('links') or {}).get('pia') or '') for t in e.get('tickets') or [])
        if not has_pia:
            continue
        r = L.setdefault(str(e['id']), {'sd': [], 'first': today, 'legacy': seed})
        r['sd'] = sorted(set(r['sd']) | sds)
    io.open(LEDGER, 'w', encoding='utf-8').write(json.dumps(L, ensure_ascii=False))
    return L


def asof_day():
    """どの日の分を見るか（既定＝今日。--asof で抜けた日）。枠が生きているかは、いつも今日で見る。"""
    if '--asof' in sys.argv:
        return datetime.date.fromisoformat(sys.argv[sys.argv.index('--asof') + 1])
    return datetime.date.today()


def due_today(e, live, grp, L=None):
    """🆕2026-10-11 ユーザー「3日前に発売のものをチェックするんだよ／そして、さらに3日後にまだチェックする」
    ＝枠の発売日から3日目・6日目・9日目…に見る（毎日回す）。発売日は今の startDate と控え帳（update_ledger）の両方から取る。
    控え帳を作る前から売っていて発売日が分からないエントリだけ、id で3組に分けて3日に1回。
    控え帳を作ったあとに受付中で登録したもの（発売日が見えなかった）は、控えた日を発売日の代わりにする。"""
    if not live:
        return False
    sds = {t['startDate'] for t in live if t.get('startDate')}
    r = (L or {}).get(str(e['id']))
    if r:
        sds |= set(r['sd'])
        if not sds and not r.get('legacy'):
            sds = {r['first']}
    if not sds:
        return e['id'] % 3 == grp
    td = asof_day()
    return any((td - datetime.date.fromisoformat(sd)).days > 0 and (td - datetime.date.fromisoformat(sd)).days % 3 == 0 for sd in sds)


def page_rows(url):
    r = subprocess.run([sys.executable, 'tools/pia_tickets.py', url, '--all', '--json'], capture_output=True, text=True,
                       encoding='utf-8', errors='replace', env=ENV)
    if r.returncode != 0 or not r.stdout.strip().startswith('['):
        return None
    return json.loads(r.stdout)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    today = datetime.date.today().isoformat()
    apply = '--apply' in sys.argv
    text, st, end, E = load()
    by = {e['id']: e for e in E}
    L = update_ledger(E, today)
    if '--ledger-only' in sys.argv:
        print(f'ledger {len(L)}')
        return
    if '--ids' in sys.argv:
        ids = [int(x) for x in sys.argv[sys.argv.index('--ids') + 1].split(',')]
        grp = 'ids'
    else:
        grp = int(sys.argv[sys.argv.index('--group') + 1]) if '--group' in sys.argv else asof_day().toordinal() % 3
        ids = [e['id'] for e in E if e.get('genre') != 'new' and due_today(e, live_pia(e, today), grp, L)]
        # 🆕2026-11-04 抜き打ち 43052 TOMOKI plays SAKATA（tmp/x1104/spot/rootcause.md）＝ぴあの枠が**発売前だけ**のエントリは
        #   live_pia が空＝一度も照合されず、登録のあとでぴあが足した先行（poco 11/4・プリセール 11/6）が入らなかった（753件がこの形）。
        #   発売前だけのエントリも id で3組に分けて3日に1回照合する＝MISSING（ぴあにあって登録に無い）を拾う。--no-presale で外せる
        if '--no-presale' not in sys.argv:
            seen = set(ids)
            pre = [e['id'] for e in E if e.get('genre') != 'new' and e['id'] not in seen and e['id'] % 3 == grp
                   and presale_only_pia(e, today)]
            ids += pre
            print(f'発売前だけのエントリ {len(pre)}件も照合に入れる（3日で一周）', flush=True)
    # 🆕2026-10-11：途中経過を逐次書く・--resume で続きから（夜に回して2晩とも最後まで届かず、ログが空のまま何も残らなかった）
    logday = asof_day().isoformat()
    stp = f'tmp/pia_sweep_state_{logday}.json'
    S = {'grp': str(grp), 'done': [], 'stale': [], 'missing': [], 'fetch_ng': []}
    if '--resume' in sys.argv and os.path.exists(stp):
        S0 = json.load(io.open(stp, encoding='utf-8'))
        if S0.get('grp') == str(grp):
            S = S0
    stale = [tuple(x) for x in S['stale']]
    missing = [tuple(x) for x in S['missing']]
    fetch_ng = list(S['fetch_ng'])
    qc = list(S.get('qc', []))
    cast = [(i, list(n)) for i, n in S.get('cast', [])]
    rep = io.open(f'logs/pia_sweep_{logday}.md', 'w', encoding='utf-8')
    rep.write(f'# ぴあの見直し {logday}' + ('' if logday == today else f'（{today} に取り返し）') + f'（組 {grp}・{len(ids)}件）\n\n## 途中経過\n')
    if S['done']:
        rep.write(f'- 続きから（済み {len(S["done"])}束）\n')
    rep.flush()
    for k in range(0, len(ids), 150):
        if k in S['done']:
            continue
        chunk = ids[k:k + 150]
        r = subprocess.run([sys.executable, 'tools/reconcile_pia.py', '--ids', ','.join(map(str, chunk))], capture_output=True,
                           text=True, encoding='utf-8', errors='replace', env=ENV)
        cur = None
        for line in (r.stdout or '').splitlines():
            # 🆕2026-12-01 抜き打ち 1614 ザ・ワイルドワンズ（tmp/x1201/spot/rootcause.md）＝ぴあの出演者の欄にあって登録に無い名前
            m = re.match(r'🟠CAST id=(\d+) 出演者の欄に無い: (.+)$', line)
            if m:
                cast.append((int(m.group(1)), m.group(2).split(' / ')))
                continue
            m = re.match(r'\S+ id=(\d+) ', line)
            if m:
                cur = int(m.group(1))
                continue
            if cur is None:
                continue
            m = re.search(r'STALE 登録「(.+?)」\((\d{4}-\d{2}-\d{2})\)', line)
            if m:
                stale.append((cur, m.group(1), m.group(2)))
            elif re.search(r'MISSING ぴあに', line):
                missing.append((cur, line.strip()))
            elif re.search(r'❌FETCH ぴあ', line):
                fetch_ng.append(cur)
            elif '❌QC-' in line and cur not in qc:
                # 🆕2026-11-19 抜き打ち 2440 RENT（tmp/x1119/spot/rootcause.md A）＝締切・県・公演日が実ページと違う ❌QC を
                #   見直しが拾っていなかった（STALE と MISSING しか読まない）。取り直しの組に入れる
                qc.append(cur)
        print(f'照合 {min(k + 150, len(ids))}/{len(ids)}  STALE {len(stale)} MISSING {len(missing)}', flush=True)
        S.update(done=S['done'] + [k], stale=stale, missing=missing, fetch_ng=fetch_ng, qc=qc, cast=cast)
        json.dump(S, io.open(stp, 'w', encoding='utf-8'), ensure_ascii=False)
        rep.write(f'- {datetime.datetime.now():%H:%M} 照合 {min(k + 150, len(ids))}/{len(ids)}  STALE {len(stale)} MISSING {len(missing)} 混雑 {len(fetch_ng)}\n')
        rep.flush()
    rep.write('\n')
    marked, ended, unread, cancelled = [], [], [], []
    # 🆕12/1 夜 すちこ「他に中止がないか見回って」＝672 The Novembers 東京 12/2 が「この公演は延期になりました」なのに 12/1 まで買える形で出ていた
    #   ＝延期もその日の公演は無い＝同じく枠を外す（振替日は売り場に新しく出た時に取りこぼしとして拾う・推測で日付を作らない）
    CANCEL = re.compile(r'公演は中止|公演中止|開催中止|中止になりました|延期になりました|公演延期|開催延期')
    cache = {}
    for i, pre, d in stale:
        e = by.get(i)
        if not e:
            continue
        cand = [t for t in e.get('tickets') or [] if (t.get('type') or '').startswith(pre) and (t.get('date') or '') == d and not t.get('soldout')]
        if not cand:
            continue
        t = cand[0]
        url = t.get('url') or (e.get('links') or {}).get('pia') or ''
        if url not in cache:
            cache[url] = page_rows(url)
        rows = cache[url]
        if rows is None:
            unread.append((i, t['type']))
            continue
        pm = PERF.search(t['type'])
        if not pm:
            unread.append((i, t['type']))
            continue
        prefs = [p for p in pm.group(1).split('・') if p]
        y = 2027 if pm.group(2) else 2026
        d0 = '%d-%02d-%02d' % (y, int(pm.group(3)), int(pm.group(4)))
        hit = [r for r in rows if (r.get('perfdate') or '') <= d0 <= (r.get('perf_end') or r.get('perfdate') or '')
               and (not prefs or any(p in (r.get('pref') or '') for p in prefs))]
        # 🆕2026-11-02 抜き打ち 7728 ZION（tmp/x1102/spot/rootcause.md A）＝同じ回の別の券種（「オフィシャル抽選先行＝抽選受付終了」）が
        #   混ざって「受付終了が全部 予定枚数」を満たさず、予定枚数終了の一般発売に印を付けていなかった（10/31〜11/2 で264枠）。
        #   登録の枠と同じ券種（type の「（」より前＝ぴあのカードの title の「／」より前）の行だけで判定する。絞れない時だけ今までどおり。
        _nk = lambda s: re.sub(r'\s+', '', unicodedata.normalize('NFKC', s or ''))
        _kind = _nk(re.sub(r'（.*$', '', t['type']))
        _same = [r for r in hit if _kind and _nk((r.get('title') or '').split('／')[0]) == _kind]
        if _same:
            hit = _same
        # 🆕2026-12-01 お問い合わせ（主催）6730 ふたりの巨匠＝ぴあは 10/11 から「この公演は中止になりました」なのに、下の「触らない」に入れて
        #   毎回の記録に出すだけで、11/30 まで「販売中・本日締切」で載せていた（7674 CAT POWER 大阪・3891 THE MODS 福岡も同じ）
        #   ＝その回の行が全部「中止」なら公演中止＝その枠を外す（枠が残らないカードはカードごと外して logs/removed に直URL）
        if hit and all(CANCEL.search(r.get('statustext') or '') for r in hit):
            cancelled.append((i, t['type'], url))
        elif hit and all(SOLD.search(r.get('statustext') or '') for r in hit if r.get('state') == '受付終了') \
                and any(SOLD.search(r.get('statustext') or '') for r in hit) and not any(r.get('state') in ('受付中', '発売前') for r in hit):
            marked.append((i, t['type']))
        else:
            ended.append((i, t['type'], '／'.join(sorted({r.get('statustext') or '' for r in hit})) or '同じ回の券種が見つからない'))
            # 🆕2026-11-19 抜き打ち 2440 RENT＝登録の枠が「買える枠に無い」のに、ぴあの同じ回は受付中（販売期間中）
            #   ＝締切か券種が登録とずれている（愛知「〜12/3 23:59」⇔ ぴあ「～ 2026/11/25(水) 9:59」・11/10 からずっと「触らない」で流れた）。
            #   取り直しの組に入れる（heal_stale_deadlines --ids → 止まれば足し算）
            if any(r.get('state') == '受付中' for r in hit) and not any(x[0] == i for x in missing):
                missing.append((i, '💤STALE 登録「%s」だがぴあの同じ回は受付中＝締切・券種のずれ（取り直し）' % t['type']))
    for i in qc:
        if not any(x[0] == i for x in missing):
            missing.append((i, '❌QC 表示（締切・県・公演日）が実ページと違う（取り直し）'))
    # 🆕12/1 出演者を足すのは、ぴあの欄から読めた名前が10人までの時だけ（寄席の31人のような長い欄は足さずに報告＝11/2夜「3人くらいまで」はお気に入り欄の話）
    cast_add = [(i, n) for i, n in cast if 1 <= len(n) <= 10]
    cast_long = [(i, n) for i, n in cast if len(n) > 10]
    dropped_cards = []
    if apply and (marked or cast_add or cancelled):
        # 🚨照合に何時間もかかる＝そのあいだに他の道具が index.html を書く。最初に読んだ E を書き戻すと上書きになるので、
        #   書く直前に読み直して、印だけを当てる
        text, st, end, E = load()
        by2 = {e['id']: e for e in E}
        for i, ty in marked:
            for t in (by2.get(i) or {}).get('tickets') or []:
                if t.get('type') == ty and not t.get('soldout'):
                    t['soldout'] = True
                    t['soldoutSince'] = today
                    break
        for i, n in cast_add:
            e2 = by2.get(i)
            if e2 and e2.get('artist'):
                have = e2['artist']
                add = [x for x in n if x not in have]
                if add:
                    e2['artist'] = have + '／' + '／'.join(add)
        for i, ty, u in cancelled:
            e2 = by2.get(i)
            if not e2:
                continue
            e2['tickets'] = [t for t in e2.get('tickets') or [] if t.get('type') != ty]
            if not e2['tickets']:
                dropped_cards.append((i, e2.get('name') or '', e2.get('dateLabel') or '', u))
        if dropped_cards:
            gone = {i for i, *_ in dropped_cards}
            E[:] = [e for e in E if e['id'] not in gone]
            with io.open(f'logs/removed_{today}.md', 'a', encoding='utf-8') as lf:
                for i, nm, dl, u in dropped_cards:
                    lf.write(f'- id={i} {nm} ／ {dl}＝公演中止（ぴあ「この公演は中止になりました」・pia_soldout_sweep）\n  - {u}\n')
        save(text, st, end, E)
    rep.write(f'## 出演者の欄に足した {len(cast_add)}件{"" if apply else "（下見）"}\n')
    for i, n in cast_add:
        rep.write(f'- id{i} {(by[i].get("name") or "")[:30]}｜' + '／'.join(n) + '\n')
    if cast_long:
        rep.write(f'\n## ぴあの出演者が10人より多い＝足していない {len(cast_long)}件\n')
        for i, n in cast_long:
            rep.write(f'- id{i} {(by[i].get("name") or "")[:30]}｜{len(n)}人\n')
    rep.write('\n')
    rep.write(f'## 売り切れの印を付けた {len(marked)}枠{"" if apply else "（下見）"}\n')
    for i, ty in marked:
        rep.write(f'- id{i} {(by[i].get("name") or "")[:30]}｜{ty}\n')
    rep.write(f'\n## 🚫 公演中止・延期＝枠を外した {len(cancelled)}枠（カードごと外した {len(dropped_cards)}件）{"" if apply else "（下見）"}\n')
    for i, ty, u in cancelled:
        rep.write(f'- id{i} {(by[i].get("name") or "")[:30]}｜{ty}｜{u}\n')
    rep.write(f'\n## 買える枠に無いが売り切れではない（触らない） {len(ended)}枠\n')
    for i, ty, why in ended:
        rep.write(f'- id{i} {(by[i].get("name") or "")[:30]}｜{ty}｜ぴあ：{why}\n')
    rep.write(f'\n## ぴあにあって登録に無い（取り直し） {len(missing)}\n')
    for i, l in missing:
        rep.write(f'- id{i} {l}\n')
    rep.write(f'\n## 読めなかった {len(fetch_ng) + len(unread)}\n')
    for i in fetch_ng:
        rep.write(f'- id{i} 混雑ページ\n')
    for i, ty in unread:
        rep.write(f'- id{i} {ty}\n')
    print(f'=== 照合 {len(ids)}件 / 売り切れの印 {len(marked)} / 売り切れ以外 {len(ended)} / 取りこぼし {len(missing)} / 読めず {len(fetch_ng) + len(unread)} → logs/pia_sweep_{logday}.md ===')
    io.open('tmp/pia_sweep_missing_ids.txt', 'w', encoding='utf-8').write(','.join(str(i) for i in sorted({i for i, _ in missing})))


if __name__ == '__main__':
    main()
