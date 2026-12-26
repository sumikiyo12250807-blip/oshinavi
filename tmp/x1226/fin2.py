# -*- coding: utf-8 -*-
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
T = '2026-12-26'; LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fin2'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    e = next(x for x in E if x['id'] == 65647)
    t = [t for t in e['tickets'] if t['type'].startswith('【一部】')]; assert len(t) == 1
    t[0].update(soldout=True, soldoutSince=T, saleEnded=True, saleEndedSince=T)
    p, end, _ = C.locate(h); x = h[:p] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    for a in (['tools/fill_span_from_slots.py', '--apply'], ['tools/compact_events.py', '--apply'], ['tmp/heal_head_compare_1805.py']):
        r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True)
        print(a[0], r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-2500:].strip())
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True); print(r.returncode, r.stdout.decode('utf-8', 'replace'))
