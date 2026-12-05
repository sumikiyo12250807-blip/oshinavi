# -*- coding: utf-8 -*-
# 55099 髙木竜馬 千葉 4/4 の一般発売（12/9 10:00発売）に e+ の締切 R9年 4/4 11:00 を入れる（記事の係が e+ で読んだ・同じカードのほかの枠と同じ書き方）
import io, os, sys, time, subprocess, atexit
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_55099'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
atexit.register(lambda: os.path.exists(LK) and os.remove(LK))
o = io.open('tmp/x1205/art05/fix_55099.txt', 'w', encoding='utf-8')
t = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(t)
n = 0
for e in E:
    if e['id'] != 55099:
        continue
    for k in e['tickets']:
        if k.get('type') == '先着一般発売（千葉 R9年 4/4 14:00公演）12/9 10:00発売':
            k['type'] = '先着一般発売（千葉 R9年 4/4 14:00公演）12/9 10:00発売〜4/4 11:00'
            k['date'] = '2027-04-04'
            n += 1
o.write('直した枠 %d\n' % n)
assert n == 1
s, end, _ = C.locate(t)
t2 = t[:s] + C.dump(E, C.is_compact(t)) + t[end:]
assert '\r\r\n' not in t2
io.open('index.html', 'w', encoding='utf-8', newline='').write(t2)
os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('render rc=%d %s\n' % (r.returncode, r.stdout[-400:]))
if '描画失敗0' in r.stdout:
    io.open('tmp/x1205/art05/msg_55099.txt', 'w', encoding='utf-8').write(
        '12/5 昼（commit だけ・夜の push に乗る）：55099 髙木竜馬 千葉 R9年 4/4 の一般発売（12/9 10:00）に e+ の締切 4/4 11:00 を入れた（記事の材料集めで e+ のページで確かめた）・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1205/art05/msg_55099.txt', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('commit rc=%d\n' % c.returncode)
o.close()
