# -*- coding: utf-8 -*-
# TicketDive（すちこ 11/12「新着の上の方に並べて」）：番人 → 投入（鍵）→ 新着の並び（NEW_ORDER）の先頭へ → 番人 --ids → commit
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1115/ticketdive/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'td_inject.txt', 'w', encoding='utf-8')
def W(m):
    log.write(m + '\n'); log.flush()
def run(a, keep=2500):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d %s\n%s\n%s' % (' '.join(a)[:90], r.returncode, time.strftime('%H:%M:%S'), r.stdout[-keep:], r.stderr[-500:]))
    return r
def lock():
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_inject'); os.close(fd); return
        except FileExistsError:
            time.sleep(10)
# 朝の組み上がりは古くなる（発売が始まった受付）＝いまの売り場から集め直して組み直す
# 🆕11/25 上限 100 を外した（11/24 すちこ「これはこれで全部なの？」＝710 のうち 281 を読んでいなかった）
run(['tools/ticketdive_harvest.py', '--out', D + 'harvest2.json'], 800)
run(['tools/build_ticketdive_entries.py', D + 'harvest2.json', '--out', D + 'built.json'], 800)
g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])
# 🆕12/4 深夜：売り場で 404（消えた公演）の1件だけで 385件まるごと止まった → 食い違い0で、読めないのが全部 404 なら、その分だけ外して番人をもう一度
if g.returncode != 0 and re.search(r'ng=0 ', g.stdout + g.stderr):
    _rep = io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read()
    _bad = re.findall(r'❌ id=\d+ (event/\S+) 読めなかった: (.*)', _rep)
    if _bad and all('404' in m for _, m in _bad):
        _J = json.load(io.open(D + 'built.json', encoding='utf-8'))
        _paths = [p for p, _ in _bad]
        _J['entries'] = [b for b in _J['entries'] if not any(p in json.dumps(b, ensure_ascii=False) for p in _paths)]
        json.dump(_J, io.open(D + 'built.json', 'w', encoding='utf-8'), ensure_ascii=False)
        W('売り場で 404 の %d件を外して番人をもう一度 %s' % (len(_paths), _paths))
        g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])
# 🆕12/21 朝：集めたあと番人までの30分で売り切れた1件（グーテンバーグ！一般販売）だけで 509件まるごと止まった
#  → 読めない0で、食い違いが5件以下なら、その公演だけ外して番人をもう一度（外した分は次の集めで今の状態のまま組み直す）
_m = re.search(r'ng=(\d+) fetcherr=(\d+)', g.stdout + g.stderr)
if g.returncode != 0 and _m and 0 < int(_m.group(1)) <= 5 and _m.group(2) == '0':
    _rep = io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read()
    _urls = re.findall(r'🚨 id=\d+ .*\n\s+(https://ticketdive\.com/event/\S+)', _rep)
    if len(_urls) == int(_m.group(1)):
        _paths = [u.split('ticketdive.com/')[1] for u in _urls]
        _J = json.load(io.open(D + 'built.json', encoding='utf-8'))
        _n0 = len(_J['entries'])
        _J['entries'] = [b for b in _J['entries'] if not any(p in json.dumps(b, ensure_ascii=False) for p in _paths)]
        json.dump(_J, io.open(D + 'built.json', 'w', encoding='utf-8'), ensure_ascii=False)
        W('食い違いの %d件だけ外して番人をもう一度（%d→%d件）%s' % (len(_paths), _n0, len(_J['entries']), _paths))
        g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])
if g.returncode != 0:
    W('番人が鳴った＝投入しない'); log.close(); io.open(D + 'done', 'w').write('gate'); sys.exit(1)
def ids_td():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return {e['id'] for e in E if e.get('genre') == 'new' and 'ticketdive.com' in json.dumps(e.get('links') or {}) + json.dumps(e.get('tickets') or [])}
before = ids_td()
lock()
try:
    run(['tools/inject_ticketdive.py', D + 'built.json', '--apply'])
    new = sorted(ids_td() - before)
    W('入れた %d件 %s〜%s' % (len(new), new[:1], new[-1:]))
    t = io.open('index.html', encoding='utf-8', newline='').read()
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', t)
    cur = [x.strip() for x in mo.group(1).split(',') if x.strip()]
    ns = [str(x) for x in new]
    order = ns + [x for x in cur if x not in set(ns)]
    t = t[:mo.start(1)] + ','.join(order) + t[mo.end(1):]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
    W('NEW_ORDER 先頭へ %d件・全体 %d' % (len(ns), len(order)))
    json.dump(new, io.open(D + 'td_new_ids.json', 'w'))
finally:
    os.remove(LK)
if new:
    run(['tools/gate_ticketdive_slots.py', '--ids', ','.join(map(str, new))])
io.open('tmp/x1115/msg_td2.txt', 'w', encoding='utf-8').write(
    '12/25 昼の収集（commit だけ）：TicketDive の新しい公演を集めて新着の先頭へ（上限なし）＝番人 → inject_ticketdive --apply %d件\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
    'Claude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % len(new))
run(['tmp/x1112/commit.py', 'tmp/x1115/msg_td2.txt'])
W('終わり')
io.open(D + 'done', 'w').write('ok')
log.close()
