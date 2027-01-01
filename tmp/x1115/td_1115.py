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
# 12/31：公演名が1件変わっただけで 247件が止まった → 食い違いのカードだけ外し（全体の1割まで）、番人をもう一度
# 🆕1/1 集計の行は stderr に出る＝stdout だけ見ていて 404 の決まりが効かなかった
if g.returncode != 0 and not re.search(r'ng=0 ', g.stdout + g.stderr):
    _rep = io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read()
    _u = re.findall(r'🚨 id=\d+ [^\n]*\n\s+(https://ticketdive\.com/event/\S+)', _rep)
    _J = json.load(io.open(D + 'built.json', encoding='utf-8')); _n = len(_J['entries'])
    if _u and len(_u) <= max(3, _n // 10):
        _J['entries'] = [b for b in _J['entries'] if (b.get('links') or {}).get('ticketdive') not in _u]
        json.dump(_J, io.open(D + 'built.json', 'w', encoding='utf-8'), ensure_ascii=False)
        W('食い違いの %d件を外して番人をもう一度 %s' % (len(_u), _u))
        g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])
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
    run(['tools/inject_ticketdive.py', D + 'built.json', '--apply', '--same-name-ok'])   # 12/31 同名だけで別の日の公演を外していた（1晩で166件）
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
    '11/15（commit だけ）：TicketDive の新しい公演を集めて新着の先頭へ（11/12 から集めていなかった＝毎日の列に入れる）＝番人 → inject_ticketdive --apply %d件\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
    'Claude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n' % len(new))
run(['tmp/x1112/commit.py', 'tmp/x1115/msg_td2.txt'])
W('終わり')
io.open(D + 'done', 'w').write('ok')
log.close()
