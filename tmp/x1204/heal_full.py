# -*- coding: utf-8 -*-
# 12/4 昼：昼の便（noon04＝ぴあの見直し）が終わるのを待ってから（ぴあを同時に叩かない）
#  ① 今日発売で締切の無い5枚のぴあのページを読む（peek_today・書かない）
#  ② 隠れ枠ヒールを全件で：build → 鍵の中で apply → 止まった分は足し算 → HEAD比べ → compact → check_order → 画面の番人 → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1204/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal_full.txt', 'w', encoding='utf-8')
def run(a, out=None):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    if out:
        io.open(D + out, 'w', encoding='utf-8').write(t)
    log.write(time.strftime('%H:%M:%S ') + '=== %s rc %d\n%s\n' % (' '.join(a)[:80], r.returncode, t.strip()[-600:])); log.flush()
    return t
while not os.path.exists(D + 'noon04.done'):
    time.sleep(30)
log.write(time.strftime('%H:%M:%S ') + '昼の便が終わった\n'); log.flush()
run([D + 'peek_today.py'])
run(['tools/heal_stale_deadlines.py', '--build'], 'heal_full_build.txt')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_full1204'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = run(['tools/heal_stale_deadlines.py', '--apply'], 'heal_full_apply.txt')
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal_full_union.txt')
    hc = run(['tmp/heal_head_compare_1805.py'], 'heal_full_hc.txt')
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
co = run(['tools/check_order.js'])
r = run(['tools/gate_badge_render.js'])
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = '枠が消えたエントリ 0件' in hc and '描画失敗0' in r and h.count('\r\r\n') == 0
log.write('ok=%s\n' % ok)
if ok:
    io.open(D + 'msg_heal_full.txt', 'w', encoding='utf-8').write(
        '12/4 昼（commit だけ）：隠れ枠ヒール全件（build → apply・止まった分は足し算・HEAD比べ 消えた0・compact・check_order・描画失敗0）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    run(['tmp/x1112/commit.py', D + 'msg_heal_full.txt', 'index.html', 'tmp/heal_stale.json', D + 'heal_full.py', D + 'heal_full.txt', D + 'peek_today.py'])
else:
    log.write('🚨 commit しない（あたしが見る）\n')
log.close()
print('ok' if ok else 'stop')
