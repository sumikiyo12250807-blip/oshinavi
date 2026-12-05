# -*- coding: utf-8 -*-
# 12/6 発売の X 5本：指紋（post_hash.txt）と予約の JS（js_<名>.txt）を x1204 の形で作る（19:31 から15分おき・動画は mat02 お笑い・mat03 J-POP）
#  ＋ 動画を番人 check_x_video にかける・10MB を超えたら tmp/video/matome1205x/ に詰める
import io, glob, hashlib, re, os, unicodedata, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
X = R + 'tmp/x1205/x/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
o = io.open(X + 'post_hash.txt', 'w', encoding='utf-8')
for f in sorted(glob.glob(X + 'post/*.txt')):
    t = io.open(f, encoding='utf-8').read()
    h = hashlib.sha256(re.sub(r'\s', '', t).encode('utf-8')).hexdigest()
    odd = [c for c in t if c in '\u3099\u309a\u200d' or '\uff61' <= c <= '\uff9f']
    nfc = unicodedata.normalize('NFC', t) != t
    o.write('%s %s 字数%d 変わった字%s NFC違い%s 頭=%s\n' % (os.path.basename(f), h, len(t), odd or 'なし', nfc, t.strip().splitlines()[0][:30]))
o.close()
s = io.open(R + 'tmp/x1204/x/mkjs.py', encoding='utf-8').read().replace('tmp/x1204/x/', 'tmp/x1205/x/')
assert 'x1204' not in s and '(Dec|12月)' in s
io.open(X + 'mkjs.py', 'w', encoding='utf-8').write(s)
for a in [['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v'], ['mat04', '20', '16'], ['shu01', '20', '31']]:
    subprocess.run([sys.executable, X + 'mkjs.py'] + a, check=True)
out = io.open(X + 'mk_sched.txt', 'w', encoding='utf-8')
out.write('いま %s\n' % time.strftime('%H:%M:%S'))
out.write(io.open(X + 'post_hash.txt', encoding='utf-8').read())
import imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe()
D = R + 'tmp/video/matome1206x/'
os.makedirs(D, exist_ok=True)
for post, kind in (('mat02', 'owarai'), ('mat03', 'pop')):
    V = 'C:/Users/user/Downloads/oshinavi_1206_%s_matome_x.mp4' % kind
    if not os.path.exists(V):
        out.write('動画 %s 無い\n' % V)
        continue
    use = V
    if os.path.getsize(V) >= 10 * 1048576:
        info = subprocess.run([ff, '-i', V], capture_output=True, text=True, errors='replace').stderr
        m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', info)
        dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        vk = int((9.0 * 8 * 1024) / dur) - 128
        use = D + os.path.basename(V)
        subprocess.run([ff, '-y', '-v', 'error', '-i', V, '-c:v', 'libx264', '-b:v', f'{vk}k', '-maxrate', f'{vk}k',
                        '-bufsize', f'{2 * vk}k', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', use], capture_output=True, text=True, errors='replace')
    out.write('動画 %s 元 %.2fMB → 使う %s %.2fMB\n' % (kind, os.path.getsize(V) / 1048576, use, os.path.getsize(use) / 1048576))
    c = subprocess.run([sys.executable, R + 'tools/check_x_video.py', X + 'post/%s.txt' % post, use], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('check_x_video rc %d\n%s\n' % (c.returncode, (c.stdout + c.stderr).strip()[-800:]))
out.write('おわり %s\n' % time.strftime('%H:%M:%S'))
out.close()
print('ok')
