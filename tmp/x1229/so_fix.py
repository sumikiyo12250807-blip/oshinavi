# フラカン 長崎 1/17（39382）・下北沢 2/4（45034）＝イープラスで「予定枚数終了」（12/29 に確かめた）→ 印
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
T = {39382: '0039320001-P0030706P021001', 45034: '4605140001-P0030001P021001'}
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'so_fix'); os.close(fd); break
    except FileExistsError: time.sleep(5)
n = 0
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s)
    for e in E:
        for t in e['tickets'] if e['id'] in T else []:
            if (t.get('url') or '').endswith(T[e['id']]):
                print(e['id'], t['type'], '印', t.get('soldout'))
                if not t.get('soldout'): t['soldout'] = True; t['soldoutSince'] = '2026-12-29'; n += 1
    if n:
        new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
print('付けた', n)
env = dict(os.environ, PYTHONIOENCODING='utf-8'); r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', env=env); print(r.returncode, r.stdout[-300:])
if n and r.returncode == 0:
    m = 'tmp/x1229/msg_so.txt'
    io.open(m, 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：フラワーカンパニーズの長崎・下北沢に予定枚数終了の印（39382・45034）・記事3本の本文（すちこの OK 前）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    A = 'tmp/x1229/art29/'
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, 'index.html', 'tmp/x1229/so_fix.py'] + [A + f for f in ('flowercompanyz.md', 'lisani2027.md', 'arimura.md', 'sources.md', 'fc.md', 'fix_fc.py', 'mk_tools.py', 'mk_page.py')], env=env); print('commit', r.returncode)
