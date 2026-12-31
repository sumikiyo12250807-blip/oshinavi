# 73787 アジロックフェス2027：出演者の欄が主催の名前だった → 売り場の説明の出演者に（TIGET 550805・もっと見る の先も原文から取る）
import html, io, os, re, subprocess, sys, time, urllib.request
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
t = open('C:/Users/user/AppData/Local/Temp/claude/s/657045585749/scratchpad/x0101src/ajirock.txt', encoding='utf-8').read()
a = t.index('\n出演\n175R') + 4; b = t.index('もっと見る', a); L = [x.strip() for x in t[a:b].split('\n') if x.strip()]
print(len(L), L); assert 10 <= len(L) <= 40 and L[0] == '175R'
LK = 'tmp/x1112/index.lock'
for _ in range(100):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_aji'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, E = C.locate(s)
    e = next(x for x in E if x['id'] == 73787); assert '実行委員会' in e['artist']; e['artist'] = '／'.join(L)
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E; C.check(s, n, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally: os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-200:])
if r.returncode: sys.exit(1)
io.open('tmp/x1231/x/msg_x.txt', 'w', encoding='utf-8').write('12/31（commit だけ・夜の push で公開）：1/1 発売の X 3本の下書き・アジロックフェス2027 の出演者を足した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
F = ['tmp/x1231/x/' + f for f in ('src01.py', 'chk01.py', 'fix_aji.py', 'post/mat01.txt', 'post/mat02.txt', 'post/mat03.txt')]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1231/x/msg_x.txt'] + F, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stderr[-300:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
