# 12/19 の止め絵（試しの前の確認）：python still1219.py o "0,12,30,47,65,81"
import os, subprocess, sys
k = sys.argv[1]
env = dict(os.environ)
if len(sys.argv) > 2:
    env['STILL_TS'] = sys.argv[2]
subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/mk_render1219.py'], check=True)
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1219.py', k, 'still'], env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-800:], r.stderr[-2500:])
