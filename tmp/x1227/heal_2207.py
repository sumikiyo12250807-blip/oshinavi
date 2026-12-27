# 12/27 22:07 夜の便：今日 20:00 発売の残り1枚（71871 鈴華ゆう子）の締切 → compact → HEAD と比べる → 番人3つを同時に
import io, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi'); L = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    t = time.time(); r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return '%s rc=%d %.0f秒\n%s%s' % (' '.join(a), r.returncode, time.time() - t, r.stdout[-700:], r.stderr[-400:])
fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_2207'); os.close(fd)
try:
    print(run(['tools/heal_stale_deadlines.py', '--ids', '71871', '--apply'])); print(run(['tools/compact_events.py', '--apply']))
finally: os.remove(L)
H = subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8').splitlines(); N = io.open('index.html', encoding='utf-8', newline='').read().splitlines()
print('行数', len(H), len(N)); d = [(a, b) for a, b in zip(H, N) if a != b]; print('変わった行', len(d))
for a, b in d[:4]: print('前', a[:120], re.findall(r'"tickets":.*', a)[:1]); print('後', b[:120], re.findall(r'"tickets":.*', b)[:1])
with ThreadPoolExecutor(3) as ex:
    for o in ex.map(run, (['tools/gate_today_started.py'], ['tools/reconcile_pia.py', '--ids', '71871'], ['tools/gate_badge_render.py', '--today', '2026-12-27,2026-12-28'])): print('---', o)
