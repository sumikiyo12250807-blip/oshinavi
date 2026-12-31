# -*- coding: utf-8 -*-
# 1/4 の仕上げを1本書き出す（試し動画の感想を待つ間に先に・直しが出たら回し直す）＝python full_0104.py o ／ p（p は o の印を待ってから＝同時に2本書き出さない）
import glob, io, os, re, subprocess, sys, time
import imageio_ffmpeg
os.chdir('C:/Users/user/oshinavi')
FF = imageio_ffmpeg.get_ffmpeg_exe(); D = 'tmp/x1231/vid/'; K = sys.argv[1]
log = io.open(D + 'full04_%s.txt' % K, 'w', encoding='utf-8')
def W(m): log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
if K == 'p':
    t = time.time()
    while not os.path.exists(D + 'full04_o.done'):
        if time.time() - t > 3600: W('🚨 お笑いが60分たっても終わらない'); sys.exit(1)
        time.sleep(5)
T0 = time.time(); W('書き出し開始')
m = subprocess.run([sys.executable, '-X', 'utf8', D + 'mk_0104.py', K], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('組み立て直し rc=%d %s' % (m.returncode, m.stderr[-800:]))
if m.returncode: sys.exit(1)
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/video/render0104%s.py' % K, K, 'full'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('書き出し rc=%d %s' % (r.returncode, r.stderr[-1500:]))
for v in sorted(glob.glob('C:/Users/user/Downloads/oshinavi_0104_*matome*.mp4')):
    if os.path.getmtime(v) < T0: continue
    q = subprocess.run([FF, '-hide_banner', '-i', v, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    W('%s %.1fMB %s %s' % (v, os.path.getsize(v) / 1e6, re.findall(r'Duration: ([\d:.]+)', q), re.findall(r'(?:mean|max)_volume: \S+ \S+', q)))
    if not v.endswith('_x.mp4'):
        subprocess.run([FF, '-y', '-v', 'error', '-i', v, '-vf', 'fps=1/6,scale=270:-1,tile=9x2', '-frames:v', '1', D + 'sheet04_%s.png' % K])
W('おわり'); io.open(D + 'full04_%s.done' % K, 'w').write(str(r.returncode)); sys.exit(r.returncode)
