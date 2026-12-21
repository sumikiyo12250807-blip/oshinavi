# -*- coding: utf-8 -*-
# 12/21 朝：e+ の「発売日を過ぎたのに締切が入っていない」枠（gate_fields H の e+ 24件ほか）＝heal_eplus_started
#   heal_eplus_started は鍵を取らない＝読む→書くまで鍵の中で回す → 画面の番人 → commit（鍵の外）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'ep_started21.txt', 'w', encoding='utf-8')
def run(a, keep=3000):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:120], r.returncode, r.stdout[-keep:], r.stderr[-800:])); log.flush()
    return r
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ep_started21'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    r = run([sys.executable, 'tools/heal_eplus_started.py', '--apply'])
finally:
    os.remove(LK)
s = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % s.count('\r\r\n'))
run(['node', 'tools/gate_badge_render.js'], 800)
run([sys.executable, 'tools/gate_fields.py'], 1500)
io.open(D + 'ep_started21_msg.txt', 'w', encoding='utf-8').write(
    '12/21 朝（commit だけ・朝の push で公開）：e+ の発売日を過ぎたのに締切の入っていない枠を、枠の e+ のページから締切を取り直した（heal_eplus_started --apply・決まらない枠は触らない・予定枚数終了は売り切れの印）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
run([sys.executable, 'tmp/x1112/commit.py', D + 'ep_started21_msg.txt', 'index.html'])
log.write(io.open('tmp/x1112/commit.txt', encoding='utf-8').read())
log.write('おわり\n'); log.close()
