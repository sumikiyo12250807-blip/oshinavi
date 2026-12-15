# 12/20 の試し動画（board＝止め絵＋540x960 の trial.mp4）：python trial1220.py o|p [board|full]
import subprocess, sys
k = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else 'board'
subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/mk_render1220.py'], check=True)
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/video/render1220.py', k, mode], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-800:], r.stderr[-2500:])
