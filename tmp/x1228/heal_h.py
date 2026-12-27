# -*- coding: utf-8 -*-
# 昨夜発売が始まった TicketDive のカード（gate_fields の H）に締切を入れる＋枠の県をカードの県に足す（N）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a): return subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
hs = {int(x) for x in re.findall(r'H id(\d+)', run(['tools/gate_fields.py']).stdout)}
t = io.open('index.html', encoding='utf-8', newline='').read(); E = C.locate(t)[2]
td = sorted(e['id'] for e in E if e['id'] in hs and (e['links'].get('ticketdive')))
print('H', len(hs), 'TicketDive', len(td), 'ほか', sorted(hs - set(td)), flush=True)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_h'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    for a in (['tools/heal_ticketdive.py', '--ids', ','.join(map(str, td)), '--sleep', '1.5', '--apply'], ['tools/fill_entry_pref.py', '--apply'], ['tools/compact_events.py', '--apply']):
        r = run(a); print('===', a[0], r.returncode, r.stdout[-600:], r.stderr[-300:], flush=True); assert r.returncode == 0, a[0]
finally:
    os.remove(LK)
o = run(['tools/gate_fields.py']).stdout
print('\n'.join(l for l in o.splitlines() if re.match(r'\s*[A-LN-Z] id', l)))
