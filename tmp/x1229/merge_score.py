# SCORE!! 57639（1公演ページ・終わった先行）を 58993（まとめページ）に寄せる。記事の見張りの番号からも 57639 を外す（58993 は残る）→ 番人 → commit
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
j = 'tools/pickup_articles.json'; q = io.open(j, encoding='utf-8', newline='').read()
q2, n = re.subn(r'(?m)^ +57639,\r?\n', '', q); assert n == 1; json.loads(q2)
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'score'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); by = {e['id']: e for e in E}; A, B = by[58993], by[57639]; n0 = len(E)
    for t in B['tickets']: t.setdefault('url', B['links']['pia']); A['tickets'].insert(0, t)
    for t in A['tickets']: t.setdefault('url', B['links']['pia']); print(t)
    E = [e for e in E if e['id'] != 57639]; assert len(E) == n0 - 1
    new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E); io.open('index.html', 'w', encoding='utf-8', newline='').write(new); io.open(j, 'w', encoding='utf-8', newline='').write(q2)
    io.open('logs/removed_2026-12-29.md', 'a', encoding='utf-8').write('- id57639 %s → id58993 に寄せた｜%s\n' % (B['name'], B['links']['pia']))
finally: os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8'); ok = True
for c in ([sys.executable, 'tools/reconcile_pia.py', '--ids', '58993'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('rc', r.returncode, r.stdout[-700:], r.stderr[-300:]); ok &= r.returncode == 0
assert ok
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read()
x = '▶ 残り＝58993←57639 SCORE!!（57639 が記事につながるので触っていない・記事の番号を見てから）・62086←68864 Hi-Fi Un!corn（まとめページに番号がない）'; assert s.count(x) == 1
s = s.replace(x, '・SCORE!! も1枚に（記事の見張りの番号は 58993 が残る） ▶ 残り＝62086←68864 Hi-Fi Un!corn（まとめページに番号がない・公演 12/30 なので終わったら消える）')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = 'tmp/x1229/msg_score.txt'
io.open(m, 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：SCORE!! の2枚を1枚に（58993）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, j, 'logs/removed_2026-12-29.md', 'tmp/x1229/merge_score.py']); print(io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-250:])
