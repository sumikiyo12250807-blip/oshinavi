# 74017 の受付名を「先着一般発売（入場券…）（…）」の形にそろえる → 番人 → commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fk_name'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s)
    e = next(x for x in E if x['id'] == 74017)
    for t in e['tickets']:
        for k in ('入場券', '宿泊テント券'):
            t['type'] = t['type'].replace('先着<%s>一般発売（2日通し）' % k, '先着一般発売（%s・2日通し）' % k).replace('先着<%s>一般発売' % k, '先着一般発売（%s・1日）' % k)
        print(t['type'])
    new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8'); rc = {}
for c in ([sys.executable, 'tools/reconcile_eplus.py', '--ids', '74015,74016,74017'], [sys.executable, 'tools/gate_fields.py'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); rc[c[1]] = r.returncode; print('##', c[1], 'rc', r.returncode, r.stdout[-600:], r.stderr[-200:])
if not any(rc.values()):
    m = 'tmp/x1229/msg_fk2.txt'
    io.open(m, 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：載っていなかった3公演を新着に入れた（74015 フラワーカンパニーズ大晦日・74016 THE SUN ALSO RISES vol.432・74017 WALK INN FES! 2027）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, 'index.html', 'tmp/x1229/fk_new.py', 'tmp/x1229/fk_name.py'], env=env); print('commit', r.returncode)
