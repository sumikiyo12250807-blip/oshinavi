# 12/31 の試し動画：python trial1231.py o|p ＝組み立て直し → board（止め絵＋trial.mp4）→ 途中のコマを並べた絵 check.jpg
import subprocess, sys, time
import imageio_ffmpeg
K = sys.argv[1]; V = 'C:/Users/user/oshinavi/tmp/video/'; D = V + 'matome1231%s/' % K; t0 = time.time()
r = subprocess.run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/x1227/vid/mk_1231.py', K], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout[-200:], r.stderr[-500:]); assert r.returncode == 0
r = subprocess.run([sys.executable, '-X', 'utf8', V + 'render1231%s.py' % K, K, 'board'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('rc', r.returncode, r.stderr[-1500:]); assert r.returncode == 0
fr, sec = imageio_ffmpeg.count_frames_and_secs(D + 'trial.mp4')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-i', D + 'trial.mp4', '-vf', 'fps=20/%.2f,scale=270:-2,tile=10x2' % sec, '-frames:v', '1', D + 'check.jpg'], check=True)
print('できた', fr, '%.1f秒' % sec, 'かかった %.0f秒' % (time.time() - t0))
