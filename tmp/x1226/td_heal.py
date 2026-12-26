# -*- coding: utf-8 -*-
# 発売日を過ぎたのに締切の無いチケットダイブの枠 → 公演ページから作り直す（鍵の中で40件ずつ）→ 番人
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; LOG = 'tmp/x1226/td_heal.txt'
def W(s):
    io.open(LOG, 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + s + '\n')
io.open(LOG, 'w').close()
T = '2026-12-26'
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
ids = [e['id'] for e in E if e['date'] >= T and any('ticketdive.com' in (t.get('url') or '') and (t.get('startDate') or '9') < T
       and t['type'].endswith('発売') and not t.get('soldout') and '投票' not in t['type'] for t in e['tickets'])]
W('対象 %d %s' % (len(ids), ids))
for i in range(0, len(ids), 40):
    s = ','.join(map(str, ids[i:i + 40]))
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_heal'); os.close(fd); break
        except FileExistsError:
            time.sleep(3)
    try:
        n0 = len(C.load(io.open('index.html', encoding='utf-8', newline='').read()))
        r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/heal_ticketdive.py', '--ids', s, '--apply', '--sleep', '2'], capture_output=True, text=True, encoding='utf-8', errors='replace')
        W('heal rc %d %s' % (r.returncode, r.stderr[-300:].strip()))
        x = io.open('index.html', encoding='utf-8', newline='').read()
        assert x.rstrip().endswith('</html>') and len(C.load(x)) == n0
        io.open('tmp/x1226/td_rep_%d.txt' % (i // 40), 'w', encoding='utf-8').write(io.open('tmp/heal_ticketdive_report.txt', encoding='utf-8').read())
    finally:
        os.remove(LK)
r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_ticketdive_slots.py', '--ids', ','.join(map(str, ids)), '--sleep', '2'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('番人 rc %d %s' % (r.returncode, r.stderr[-300:].strip()))
W('おわり')
