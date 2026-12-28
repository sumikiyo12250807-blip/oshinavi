# 抜き打ちのぴあ12枚＋24999＋32920 を照合（読むだけ）。鍵を持って、昼の便のぴあと重ならないようにする
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1228/'; LK = 'tmp/x1112/index.lock'
fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_now'); os.close(fd)
try:
    S = json.load(io.open(D + 'spot/sample_pia.json', encoding='utf-8'))
    ids = ','.join([str(e['id']) for e in S] + ['24999', '32920'])
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/reconcile_pia.py', '--ids', ids], capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, PYTHONIOENCODING='utf-8'), timeout=480)
    io.open(D + 'spot_pia.txt', 'w', encoding='utf-8').write(r.stdout + r.stderr); print('rc', r.returncode); print((r.stdout + r.stderr)[-7000:])
finally: os.remove(LK)
