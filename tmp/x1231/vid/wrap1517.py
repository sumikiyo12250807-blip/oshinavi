# 72659 に「36号線」を足す（売り場の出演の欄で確認）＋控えと作業の記録に✅
import io, os, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'wrap1517'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, E = C.locate(s)
    e = next(x for x in E if x['id'] == 72659)
    if '36号線' not in e['artist']:
        e['artist'] += '／36号線'
        n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E; C.check(s, n, E)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
    print(e['artist'], len(E))
finally: os.remove(LK)
p = '.claude/state/alarms_20261231.txt'; t = io.open(p, encoding='utf-8', newline='').read()
assert t.count('\n15:17 SNS') == 1; t = t.replace('\n15:17 SNS', '\n✅済み 15:17 SNS'); io.open(p, 'w', encoding='utf-8', newline='').write(t)
p = 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); i = t.index('\n') + 1; nl = '\r\n' if t[i-2] == '\r' else '\n'
L = '- 🎬 ✅ 12/31 15:2x 1/4 発売のまとめ2本の SNS の文と表紙（tmp/x1231/vid/sns_0104.txt・表紙は Downloads/oshinavi_0104_*_thumb.jpg・ページ https://claude.ai/artifact/QN4PqR4it7yTjjDYvAojCP ）＝別の係が確かめて4か所直した。動画は2本とも すちこの返事待ち（J-POP＝試し動画の OK／お笑い＝曲のダウンロードの OK）▶ 1/1 発売の X の材料は tmp/x1231/x/（material_0101.md・see.py）まで作った・文面はこれから'
io.open(p, 'w', encoding='utf-8', newline='').write(t[:i] + L + nl + t[i:])
io.open('tmp/x1231/vid/msg_sns0104.txt', 'w', encoding='utf-8').write('12/31（commit だけ・夜の push で公開）：1/4 発売のまとめ2本の SNS の文と表紙・72659 木曜定期公演に36号線を足した・1/1 発売の X の材料\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-400:])
if r.returncode: sys.exit(1)
F = ['tmp/x1231/vid/' + f for f in ('sns_0104.txt', 'mk_sns0104.py', 'fix_sns0104.py', 'thumb0104.py', 'sns_page0104.py', 'pub_sns0104.py', 'wrap1517.py')] + ['tmp/x1231/x/' + f for f in ('mk_prep.py', 'see.py', 'material_0101.md')]
print(subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1231/vid/msg_sns0104.txt'] + F, capture_output=True, text=True, encoding='utf-8', errors='replace'))
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
