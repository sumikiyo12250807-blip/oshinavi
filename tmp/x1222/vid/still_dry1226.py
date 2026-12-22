# -*- coding: utf-8 -*-
# 12/26 曲のダウンロード待ちの間に、無音の仮の曲（同じ長さ）で止め絵を出して見せ方を確かめる（本物の曲が来たら get_songs1226 が song.mp3 を上書き）
import subprocess, sys, os, io, shutil
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(X + 'still_dry1226.txt', 'w', encoding='utf-8')
for k, dur in (('o', 90.0), ('p', 110.8)):
    d = V + 'matome1226%s/' % k
    if not os.path.exists(d + 'song.mp3'):
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(dur), '-q:a', '9', d + 'song_dry.mp3'])
        shutil.copy(d + 'song_dry.mp3', d + 'song.mp3')
        io.open(d + 'song_is_dry.txt', 'w').write('dry')
    r = subprocess.run([sys.executable, V + 'render1226.py', k, 'still'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n%s\n' % (k, r.returncode, r.stdout[-600:], r.stderr[-2500:])); log.flush()
log.close()
print(io.open(X + 'still_dry1226.txt', encoding='utf-8').read())
