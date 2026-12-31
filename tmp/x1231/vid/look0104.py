# 組み立て直して止め絵を作る：python look0104.py o|p 秒,秒,…（切ったあとの秒）
import subprocess, sys
X = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
for a in ([X + 'mk_0104.py', sys.argv[1]], [X + 'still0104.py', sys.argv[1], sys.argv[2]]):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout[-1800:], r.stderr[-1500:])
    if r.returncode: sys.exit(1)
