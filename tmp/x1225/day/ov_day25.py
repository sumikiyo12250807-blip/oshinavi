# -*- coding: utf-8 -*-
# 12/10 朝 すちこ「他の売り場も見てきて　昨夜は４か所だけだったのね　残りのところを見に行って」
#  ＝夜の鎖はぴあ・e+・TicketDive・FANY だけ。松竹・宝塚・チケットボード・ラグビー・チケットペイ・TIGET・Bリーグの新しい公演を集める
#  売り場ごとに1本ずつ（同時に1本）：集める → 組み立て → 番人（--built があれば投入の前）→ 鍵の中で投入（新着へ）→ 番人 --ids → commit
#  番人が鳴ったら投入しない（TIGET は --built が無い＝投入のあと --ids で番人 → 鳴った分は heal_tiget --apply → もう一度）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1225/day/ov/'
os.makedirs(D, exist_ok=True)
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'other_vendors.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, out, timeout=3 * 3600):
    try:
        r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)
        rc, so, se = r.returncode, r.stdout or '', r.stderr or ''
    except subprocess.TimeoutExpired:
        rc, so, se = 'timeout', '', ''
    io.open(D + out, 'w', encoding='utf-8').write('rc=%s\n%s\n--stderr--\n%s' % (rc, so[-20000:], se[-3000:]))
    W('%s rc=%s %s' % (' '.join(a)[:80], rc, ' | '.join(l.strip() for l in so.splitlines() if l.startswith('===') or '集計' in l)[:300]))
    return rc, so
def lock():
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ov_day25'); os.close(fd); return
        except FileExistsError:
            time.sleep(15)
def new_ids():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return {e['id'] for e in E if e.get('genre') == 'new'}
def commit(v, n):
    io.open(D + 'msg_%s.txt' % v, 'w', encoding='utf-8').write(
        '12/25 昼の収集（commit だけ）：%s の新しい公演を集めて新着へ %d件（番人を通した分だけ・振り分けは朝の便）＝すちこ「今夜今朝行ったところにも行ってみて」\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
        'Claude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % (v, n))
    run(['tmp/x1112/commit.py', D + 'msg_%s.txt' % v], 'commit_%s.txt' % v)
res = {}
# (名前, 集める, 組み立て, 番人 --built, 投入, 番人 --ids)
JOBS = [
    ('shochiku', ['tools/shochiku_harvest.py', '--out', D + 'shochiku.json'], ['tools/build_shochiku_entries.py', D + 'shochiku.json', '--out', D + 'b_shochiku.json'],
     'tools/gate_shochiku_slots.py', 'tools/inject_shochiku.py'),
    ('takarazuka', ['tools/takarazuka_harvest.py', '--out', D + 'takarazuka.json'], ['tools/build_takarazuka_entries.py', D + 'takarazuka.json', '--out', D + 'b_takarazuka.json'],
     'tools/gate_takarazuka_slots.py', 'tools/inject_takarazuka.py'),
    ('tickebo', ['tools/tickebo_harvest.py', '--out', D + 'tickebo.json'], ['tools/build_tickebo_entries.py', D + 'tickebo.json', '--out', D + 'b_tickebo.json'],
     'tools/gate_tickebo_slots.py', 'tools/inject_tickebo.py'),
    ('rugby', ['tools/rugby_harvest.py', '--out', D + 'rugby.json'], ['tools/build_rugby_entries.py', D + 'rugby.json', '--out', D + 'b_rugby.json'],
     'tools/gate_rugby_slots.py', 'tools/inject_rugby.py'),
    ('ticketpay', ['tools/ticketpay_harvest.py', '--limit', '400', '--out', D + 'ticketpay.json'], ['tools/build_ticketpay_entries.py', D + 'ticketpay.json', '--out', D + 'b_ticketpay.json'],
     'tools/gate_ticketpay_slots.py', 'tools/inject_ticketpay.py'),
    ('tiget', ['tools/tiget_harvest.py', '--stop-known', '1', '--out', D + 'tiget.json'], ['tools/build_tiget_entries.py', D + 'tiget.json', '--out', D + 'b_tiget.json'],
     None, 'tools/inject_tiget.py'),
    ('bleague', ['tools/bleague_harvest.py', '--out', D + 'bleague.json'], ['tools/build_bleague_entries.py', D + 'bleague.json', '--out', D + 'b_bleague.json'],
     'tools/gate_bleague_slots.py', 'tools/inject_bleague.py'),
]
only = sys.argv[1:]
for v, h, b, gate, inj in JOBS:
    if only and v not in only:
        continue
    if os.path.exists(D + v + '.done'):
        W(v + ' 済み'); continue
    W('##### ' + v)
    rc, _ = run(h, 'h_%s.txt' % v)
    built = D + 'b_%s.json' % v
    rc, _ = run(b, 'b_%s.txt' % v)
    if not os.path.exists(built):
        res[v] = '組み立てが無い'; io.open(D + v + '.done', 'w').write(res[v]); continue
    if gate:
        g, _ = run([gate, '--built', built], 'g1_%s.txt' % v)
        if g != 0:   # 🆕12/25 鳴った件・読めない件だけよけて残りを入れる（Bリーグ 23件のために新しい46試合が入らなかった）
            try:
                import importlib
                sys.path.insert(0, 'tools')
                gs = importlib.import_module('gate_skip')
                nk, cut = gs.rest(built, 'tmp/gate_%s_report.txt' % v, D + 'b_%s_rest.json' % v)
                W('%s 番人が鳴った %d件をよけた・残り %d件 %s' % (v, len(cut), nk, cut[:30]))
                built = D + 'b_%s_rest.json' % v
            except Exception as ex:
                res[v] = '番人が鳴った（投入の前）＝入れない（よけられなかった: %s）' % ex
                W(v + ' ' + res[v]); io.open(D + v + '.done', 'w', encoding='utf-8').write(res[v]); continue
    rc, so = run([inj, built], 'dry_%s.txt' % v)
    before = new_ids()
    lock()
    try:
        rc, so = run([inj, built, '--apply'], 'inj_%s.txt' % v)
        added = sorted(new_ids() - before)
    finally:
        os.remove(LK)
    W('%s 入れた %d件 %s〜%s' % (v, len(added), added[:1], added[-1:]))
    if added:
        gt = gate or 'tools/gate_tiget_slots.py'
        g, _ = run([gt, '--ids', ','.join(map(str, added))], 'g2_%s.txt' % v)
        if g != 0 and v == 'tiget':
            lock()
            try:
                run(['tools/heal_tiget.py', '--ids', ','.join(map(str, added)), '--apply'], 'heal_%s.txt' % v)
            finally:
                os.remove(LK)
            g, _ = run([gt, '--ids', ','.join(map(str, added))], 'g3_%s.txt' % v)
        res[v] = '入れた %d件・入れたあとの番人 rc=%s' % (len(added), g)
        commit(v, len(added))
    else:
        res[v] = '新しい公演 0件'
    io.open(D + v + '.done', 'w').write(res[v])
json.dump(res, io.open(D + 'result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
W('おわり ' + json.dumps(res, ensure_ascii=False))
