# 1/4 の試し動画：python trial0104.py o|p ＝組み立て直し → trial.mp4 → 途中のコマを並べた check.jpg・音の大きさ
import re, subprocess, sys, time
import imageio_ffmpeg
K = sys.argv[1]; V = 'C:/Users/user/oshinavi/tmp/video/'; D = V + 'matome0104%s/' % K; t0 = time.time(); FF = imageio_ffmpeg.get_ffmpeg_exe()
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace'); assert r.returncode == 0, r.stderr[-1500:]; return r
run([sys.executable, '-X', 'utf8', 'C:/Users/user/oshinavi/tmp/x1231/vid/mk_0104.py', K]); run([sys.executable, '-X', 'utf8', V + 'render0104%s.py' % K, K, 'board'])
fr, sec = imageio_ffmpeg.count_frames_and_secs(D + 'trial.mp4')
run([FF, '-y', '-v', 'error', '-i', D + 'trial.mp4', '-vf', 'fps=24/%.2f,scale=300:-2,crop=300:300:0:20,tile=8x3' % sec, '-frames:v', '1', D + 'check.jpg'])
q = run([FF, '-hide_banner', '-i', D + 'trial.mp4', '-af', 'volumedetect', '-vn', '-f', 'null', '-']).stderr
print('できた', fr, '%.1f秒' % sec, re.findall(r'(?:mean|max)_volume: \S+ \S+', q), 'かかった %.0f秒' % (time.time() - t0))
