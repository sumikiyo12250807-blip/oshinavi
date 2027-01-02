# 1/6 の仕上げを前半・後半の2本に分けて同時に書き出し、つなぐ（python par0106.py o|p）：mk_0106.py を回したあとに使う
#  → Downloads/oshinavi_0106_*_matome.mp4・_x.mp4（チャットに送る軽いほう）・確かめの sheet06_?.png・記録 par06_?.txt
import io, os, re, subprocess, sys, time
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe(); K = sys.argv[1]; V = 'C:/Users/user/oshinavi/tmp/video/'; D = V + 'matome0106%s/' % K; X = 'C:/Users/user/oshinavi/tmp/x0102/vid/'; t0 = time.time()
log = io.open(X + 'par06_%s.txt' % K, 'w', encoding='utf-8')
def W(m): log.write('%5.0f秒 %s\n' % (time.time() - t0, m)); log.flush(); print(m)
s = io.open(V + 'render0106%s.py' % K, encoding='utf-8').read()
def rp(s, x, z): assert s.count(x) == 1, (x[:60], s.count(x)); return s.replace(x, z)
i = s.rindex("else:\n    cmd = [FF, '-y', '-v', 'error', '-stream_loop'"); head = s[:i]; P = []
assert head.count("D + 'render0106.txt'") == 1, head.count("D + 'render0106.txt'")
for n, (a, b) in enumerate((('0', 'NN // 2'), ('NN // 2', 'NN'))):
    h = head.replace("D + 'render0106.txt'", "D + 'render0106_%d.txt'" % n)
    t = h + r'''else:
    NN = int(DUR * FPS); A_, B_ = %s, %s; VF = rp_ = VF.replace('setsar=1', 'setsar=1,trim=start_frame=%%d,setpts=PTS-STARTPTS' %% A_, 1); assert 'trim=' in VF
    if %d == 0: io.open(D + 'par.txt', 'w', encoding='utf-8').write('%%r|%%r|%%r|%%r' %% (AUD, OUTV, OUTX, DUR))
    cmd = [FF, '-y', '-v', 'error', '-stream_loop', '-1', '-i', BG, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%%dx%%d' %% (W, H), '-r', str(FPS), '-i', '-', '-filter_complex', VF + ',format=yuv420p[v]',
           '-map', '[v]', '-an', '-frames:v', str(B_ - A_), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-threads', '2', D + 'seg%d.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(A_, B_): pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); assert pr.wait() == 0
log.close()
''' % (a, b, n, n)
    f = V + 'render0106%s_%d.py' % (K, n); io.open(f, 'w', encoding='utf-8').write(t); compile(t, f, 'exec')
    P.append(subprocess.Popen([sys.executable, '-X', 'utf8', f, K, 'full'], stderr=io.open(D + 'seg%d.err' % n, 'w', encoding='utf-8')))
W('前半・後半を書き出し中'); rc = [p.wait() for p in P]; W('書き出し rc=%s' % rc)
if any(rc): W(''.join(io.open(D + 'seg%d.err' % n, encoding='utf-8', errors='replace').read()[-900:] for n in (0, 1))); sys.exit(1)
A, O, OX, DUR = [eval(v) for v in io.open(D + 'par.txt', encoding='utf-8').read().split('|')]
io.open(D + 'seg.txt', 'w').write("file 'seg0.mp4'\nfile 'seg1.mp4'\n")
def run(a): r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace'); assert r.returncode == 0, r.stderr[-900:]; return r.stderr
run([FF, '-y', '-v', 'error', '-f', 'concat', '-i', D + 'seg.txt', '-i', A, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'afade=t=out:st=%.2f:d=1.5' % (DUR - 1.5), '-t', '%.2f' % DUR, '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', O])
run([FF, '-y', '-v', 'error', '-i', O, '-c:v', 'libx264', '-b:v', '1150k', '-maxrate', '1300k', '-bufsize', '2600k', '-c:a', 'aac', '-b:a', '128k', OX])
for v in (O, OX):
    q = run([FF, '-hide_banner', '-i', v, '-af', 'volumedetect', '-vn', '-f', 'null', '-']); W('%s %.1fMB %s %s' % (v, os.path.getsize(v) / 1e6, re.findall(r'Duration: ([\d:.]+)', q), re.findall(r'(?:mean|max)_volume: \S+ \S+', q)))
run([FF, '-y', '-v', 'error', '-i', OX, '-vf', 'fps=1/2.2,scale=200:-1,crop=200:170:0:30,tile=10x4', '-frames:v', '1', X + 'sheet06_%s.png' % K])
run([FF, '-y', '-v', 'error', '-ss', '%.2f' % (DUR / 2 - .25), '-i', O, '-vf', 'scale=300:-1,tile=8x1', '-frames:v', '1', X + 'seam06_%s.png' % K]); W('おわり')
