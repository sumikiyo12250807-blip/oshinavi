# 今日 13:00 までに発売した TIGET を鍵の中で取り直す → 詰める → 結果の枠を出す
import io, os, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
IDS = '63702,64486,72565,74081,74887,74890,74910,75074,75076'
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'tiget_noon'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    for a in (['tools/heal_tiget.py', '--ids', IDS, '--apply'], ['tools/compact_events.py', '--apply']):
        r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
        print(a[0], 'rc', r.returncode, (r.stdout + r.stderr)[-1500:])
finally:
    os.remove(LK)
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
for i in map(int, IDS.split(',')):
    e = E.get(i)
    print('■', i, e and e['name'][:30])
    for t in (e or {}).get('tickets') or []: print('   ', t['type'], t.get('date'), '売切' if t.get('soldout') else '')
