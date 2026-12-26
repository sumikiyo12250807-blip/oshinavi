# -*- coding: utf-8 -*-
"""【買える枠0のカードを、数えるだけでなく売り場で取り直す】2026-12-27 新設。

🚨 なぜ作ったか：check_zero_badge.js は 8/20 からあり、毎朝 zero_badge_ids.txt に番号を書いていたが、
  取り直す道具につながっていなかった（件数だけの番人＝feedback_gate_count_only_is_not_a_gate と同じ型）。
  12/27 夜中に 735枚を売り場で見たら、ぴあ 390枚＋5枚・イープラス 7枚・楽天 8枚・TIGET 3枚・チケットペイ 5枚に、
  先行が終わったあとに出た「次の先行・一般発売」が載っていなかった。

やること（どれも今ある枠を理由なく消さない道具だけを呼ぶ・commit と push はしない）
  ① check_zero_badge.js --ids（31日より先）／--near-ids（30日以内）で番号を出す
  ② ぴあ＝reconcile_pia（20枚ずつ）→ 抜けのある番号だけ heal_stale_deadlines --build → 鍵の中で --apply と HEAD比べ
     → 公演の枠が増えたカードは fill_entry_span（会場・県・会期を足すだけ）
  ③ イープラス＝登録済みの公演ページの受付中・受付前の窓を足す
  ④ チケットボード・TicketDive・チケットペイ・TIGET＝それぞれの heal_* --apply（鍵の中）
  ⑤ 楽天＝今のページに開いている受付を報告に出す（自動では足さない＝人が見て足す）・ほか（FANY・公式サイト）は番号だけ報告

使い方：
  python -X utf8 tools/zero_refill.py                    … 31日より先と30日以内の全部
  python -X utf8 tools/zero_refill.py --near | --far     … どちらかだけ
  python -X utf8 tools/zero_refill.py --third            … 番号で3組に分けた今日の組（毎日回して3日で一周）
  python -X utf8 tools/zero_refill.py --ids 1,2
  --chain <夜通しの記録>  … 鎖がぴあを読む段に入ったら、ぴあの続きをやめる
報告＝tmp/zero_refill.txt。🚨ぴあ・e+ を読むほかの道具と同時に回さない。売り場は 0:30〜朝か平日の昼だけ。
終わったら gate_fields --ids・check_badges・gate_badge_render を見てから commit。
"""
import copy, datetime, io, json, os, re, subprocess, sys, time
ROOT = 'C:/Users/user/oshinavi'
os.chdir(ROOT); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C  # noqa: E402
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')
LK, REP = 'tmp/x1112/index.lock', 'tmp/zero_refill.txt'
TODAY = datetime.date.today()
PIA_STAGE = re.compile(r'night_\d{4}\.py|night_collect|night_onsale|zero_night|rest\d\d')


def log(s):
    print(s, flush=True); io.open(REP, 'a', encoding='utf-8').write(s + '\n')


def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=ENV)
    io.open('tmp/zero_refill_raw.txt', 'a', encoding='utf-8').write('\n### %s %s rc %d\n%s\n%s\n' % (time.strftime('%H:%M'), ' '.join(a)[:160], r.returncode, r.stdout, r.stderr[-1500:]))
    return r


class Lock:
    def __enter__(self):
        for _ in range(300):
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'zero_refill'); os.close(fd); return self
            except FileExistsError:
                time.sleep(3)
        sys.exit('鍵が空かない')

    def __exit__(self, *a):
        os.remove(LK)


def events():
    for _ in range(10):            # ほかの道具が書いている途中（中身が空）に当たることがある
        try:
            return {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
        except Exception:
            time.sleep(3)
    sys.exit('index.html が読めない')


def zero_ids(flag):
    r = subprocess.run(['node', 'tools/check_zero_badge.js', flag], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [int(x) for x in re.findall(r'\d+', r.stdout.strip().splitlines()[-1])] if r.returncode in (1, 2) and r.stdout.strip() else []


def urls(e):
    return [u for u in [t.get('url') for t in e['tickets']] + [v for k, v in (e.get('links') or {}).items() if k != 'amazon'] if u]


def shows(e):
    s = set()
    for t in e['tickets']:
        m = re.search(r'（(\D*?)\s*((?:R9年\s*)?\d[^（）]*公演)', t.get('type') or '')
        if m:
            s |= {(p, m.group(2)) for p in m.group(1).split('・')}
    return s


def busy(chain):
    if not chain:
        return False
    L = [l for l in io.open(chain, encoding='utf-8').read().splitlines() if '開始' in l]
    return bool(L and PIA_STAGE.search(L[-1]))


def do_pia(ids, chain):
    before = events(); done = []
    for k in range(0, len(ids), 20):
        if busy(chain):
            log('ぴあ：鎖がぴあの段に入った＝止める。残り %s' % ','.join(map(str, ids[k:]))); break
        g = ','.join(map(str, ids[k:k + 20]))
        r = run(['tools/reconcile_pia.py', '--quiet', '--ids', g])
        if '=== 集計' not in r.stdout:
            log('ぴあ：照合が読めない組 ' + g); continue
        miss = []
        for blk in re.split(r'\n(?=\S+ id=\d+ )', r.stdout):
            m = re.match(r'🚨 id=(\d+)', blk.strip())
            if m and 'MISSING' in blk:
                miss.append(m.group(1))
        bad = re.findall(r'❌ id=(\d+)', r.stdout)
        if bad:
            log('  ⚠️ ぴあで食い違い・読めない（手で見る） ' + ','.join(bad))
        if not miss:
            log('%s ぴあ %d/%d 抜けなし' % (time.strftime('%H:%M'), min(k + 20, len(ids)), len(ids))); continue
        m = ','.join(miss)
        b = run(['tools/heal_stale_deadlines.py', '--ids', m, '--build'])
        if '=== convert' not in b.stdout:
            log('  🚨 取り直しが読めない ' + m); continue
        with Lock():
            a = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', m])
            h = run(['tmp/heal_head_compare_1805.py'])
        n = re.search(r'=== (\d+)件 適用', a.stdout); gone = re.search(r'枠が消えたエントリ (\d+)件', h.stdout)
        log('%s ぴあ %d/%d 抜け %d枚 → 入れた %s・HEADより枠が消えた %s ｜ %s' % (time.strftime('%H:%M'), min(k + 20, len(ids)), len(ids), len(miss), n and n.group(1), gone and gone.group(1), m))
        for x in re.findall(r'  id=\d+ [^\n]*← 消えるはず[^\n]*|  📅[^\n]*', a.stdout):
            log('  ' + x.strip())
        done += [int(x) for x in miss]
    now = events()
    grow = [i for i in done if i in now and i in before and shows(now[i]) - shows(before[i])]
    if grow and not busy(chain):
        import fill_entry_span as F
        load, st = F.load, {'n': 0}
        lk = Lock()

        def load2():               # 2回目の読み（書く直前）だけ鍵を取る
            st['n'] += 1
            if st['n'] == 2:
                lk.__enter__()
            return load()
        F.load = load2
        for k in range(0, len(grow), 12):
            if busy(chain):
                log('会場：鎖がぴあの段＝止める。残り %s' % ','.join(map(str, grow[k:]))); break
            st['n'] = 0; av = sys.argv
            sys.argv = ['x', '--ids', ','.join(map(str, grow[k:k + 12])), '--apply', '--sleep', '3']
            try:
                F.main()
            finally:
                sys.argv = av
                if st['n'] >= 2:
                    lk.__exit__()
            log('会場・県・会期 %s' % io.open(F.REPORT, encoding='utf-8').read().strip().splitlines()[-1])
        F.load = load
    return done


def do_eplus(ids):
    import add_eplus_tour_shows as AD
    eh = AD._load('eh', 'tools/eplus_harvest.py'); E = events(); plan, seen = {}, set()
    for i in ids:
        for t in E[i]['tickets']:
            u = AD.strip_q(t.get('url') or ''); m = re.search(r'（([^（）\d]*?)\s*(?:R9年\s*)?\d+/\d+', t['type'])
            if 'eplus.jp/sf/detail/' not in u or '-P' not in u or u in seen or not m:
                continue
            seen.add(u); time.sleep(1.5)
            try:
                h = eh.fetch(u) or ''
            except Exception:
                h = ''
            D = {x['date'] for x in eh.parse_ld(h) if x.get('date')} if h else set()
            if len(D) != 1:
                log('  e+ 読めない・公演日が1つに決まらない id%d %s' % (i, u)); continue
            d = D.pop()
            if d < str(TODAY):
                continue
            for s in AD.make_slots(eh, h, d, m.group(1).split('・')[0], ''):
                s['url'] = u; s['type'] = re.sub(r'(抽選|先着)[□〇○]', r'\1', s['type'])
                # 同じ日に2公演あるカードは、もとの枠の開演時刻を写す
                hm = re.search(r'\d+/\d+( \d{1,2}:\d{2})公演', t['type'])
                if hm and not re.search(r'\d:\d\d公演', s['type']):
                    s['type'] = re.sub(r'(\d+/\d+)公演', r'\1%s公演' % hm.group(1), s['type'], count=1)
                plan.setdefault(i, []).append(s)
    if not plan:
        log('イープラス %d枚：足す分なし' % len(ids)); return []
    with Lock():
        s = io.open('index.html', encoding='utf-8', newline='').read(); p, end, A = C.locate(s); A = copy.deepcopy(A); n = 0
        for e in A:
            for t in plan.get(e['id'], []):
                if not any(x['type'] == t['type'] and x.get('url') == t['url'] for x in e['tickets']):
                    e['tickets'].append(t); n += 1
        y = s[:p] + C.dump(A, C.is_compact(s), '\r\n' if '\r\n' in s else '\n') + s[end:]
        assert C.load(y) == A and '\r\r\n' not in y and y.rstrip().endswith('</html>')
        io.open('index.html', 'w', encoding='utf-8', newline='').write(y)
    log('イープラス %d枚：足した %d枚 %d枠 ｜ %s' % (len(ids), len(plan), n, ','.join(map(str, plan))))
    r = run(['tools/reconcile_eplus.py', '--ids', ','.join(map(str, plan))])
    for x in re.findall(r'  id\d+ t\d+ [^\n]*', r.stdout):
        log('  e+ 食い違い' + x)
    return list(plan)


def do_heals(E, ids):
    out = []
    for host, tool in (('ticket.tickebo.jp', 'heal_tickebo'), ('ticketdive.com', 'heal_ticketdive'), ('ticketpay.jp', 'heal_ticketpay'), ('tiget.net', 'heal_tiget')):
        g = [i for i in ids if any(host in (t.get('url') or '') for t in E[i]['tickets'])]
        if not g:
            continue
        with Lock():
            r = run(['tools/%s.py' % tool, '--ids', ','.join(map(str, g)), '--apply'])
        log('%s %d枚：%s' % (host, len(g), ((r.stdout + r.stderr).strip().splitlines() or ['出力なし'])[-1][:140])); out += g
        for x in re.findall(r'❌[^\n]*', io.open('tmp/%s_report.txt' % tool, encoding='utf-8').read()):
            log('  ' + x + '（ページが作り直されていないか _siblings や番号の近くを見る）')
    return out


def do_rakuten(E, ids):
    import rakuten_harvest as R, reconcile_rakuten as Q
    for i in ids:
        for u in dict.fromkeys(Q.raw_url(x) for x in urls(E[i]) if Q.RAKUTEN_URL.search(x)):
            time.sleep(2)
            try:
                b = R.fetch(u); P, W = R.parse_perfs(b), R.parse_windows(b)
                if not P and not W:
                    j = R.parse_event_json(b) or {}; P, W = j.get('perfs') or [], j.get('windows') or []
            except Exception as ex:
                log('  楽天 読めない id%d %s' % (i, str(ex)[:50])); continue
            op = [p for p in P if (p.get('sale_end') or '')[:10] >= str(TODAY)]
            if op:
                log('  🚨楽天 受付あり（手で足す） id%d %s ｜ %s ｜ %s' % (i, E[i]['name'][:30], [(p['date'], p.get('pref'), p.get('sale_start'), p.get('sale_end')) for p in op][:6], [(w['type'], w['timming']) for w in W]))


def main():
    a = sys.argv
    chain = a[a.index('--chain') + 1] if '--chain' in a else None
    if '--ids' in a:
        ids = [int(x) for x in a[a.index('--ids') + 1].split(',')]
    else:
        ids = ([] if '--near' in a else zero_ids('--ids')) + ([] if '--far' in a else zero_ids('--near-ids'))
    if '--third' in a:
        ids = [i for i in ids if i % 3 == TODAY.toordinal() % 3]
    io.open(REP, 'w', encoding='utf-8').write('')
    E = events(); ids = [i for i in dict.fromkeys(ids) if i in E]
    has = lambda i, s: any(s in u for u in urls(E[i]))
    pia = [i for i in ids if has(i, 'pia.jp')]; rest = [i for i in ids if i not in set(pia)]
    ep = [i for i in rest if has(i, 'eplus.jp/sf/detail/')]
    rk = [i for i in rest if any(re.search(r'rakuten|linksynergy', u) for u in urls(E[i]))]
    log('=== zero_refill %s 買える枠0 %d枚（ぴあ %d・イープラス %d・楽天 %d）' % (time.strftime('%m/%d %H:%M'), len(ids), len(pia), len(ep), len(rk)))
    hl = do_heals(E, rest); fixed = do_eplus(ep) if ep else []
    do_rakuten(E, rk)
    ot = [i for i in rest if i not in set(ep) | set(rk) | set(hl)]
    log('ほか（FANY・公式サイト＝ここでは見ない） %d枚 %s' % (len(ot), ','.join(map(str, ot))))
    fixed += do_pia(pia, chain)
    log('=== おわり %s 直した番号 %s' % (time.strftime('%H:%M'), ','.join(map(str, fixed))))


if __name__ == '__main__':
    main()
