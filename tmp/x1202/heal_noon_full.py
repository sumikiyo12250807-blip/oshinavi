# -*- coding: utf-8 -*-
# 12/2 昼の隠れ枠ヒール（全件）：build → 鍵の中で apply → 止まった分は足し算 → HEAD比べ → 詰める → check_order → 画面の番人 → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal_noon_full.txt', 'w', encoding='utf-8')
def run(a, out=None, keep=2500):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    if out:
        io.open(D + out, 'w', encoding='utf-8').write(t)
    log.write('%s === %s rc=%d\n%s\n' % (time.strftime('%H:%M:%S'), ' '.join(a)[:90], r.returncode, t.strip()[-keep:])); log.flush()
    return t
run(['tools/heal_stale_deadlines.py', '--build'], 'heal_noon_build.txt', keep=800)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal_noon_full'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = run(['tools/heal_stale_deadlines.py', '--apply'], 'heal_noon_apply.txt', keep=1500)
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            log.write('止まった %d：%s\n' % (len(b), b[:30]))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal_noon_union.txt', keep=800)
    hc = run(['tmp/heal_head_compare_1805.py'], 'heal_noon_hc.txt', keep=3000)
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
co = run(['tools/check_order.js'], 'heal_noon_order.txt', keep=600)
r = run(['tools/gate_badge_render.js'])
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = '描画失敗0' in r and h.count('\r\r\n') == 0 and '枠が消えたエントリ 0件' in hc
log.write('ok=%s\n' % ok)
if ok:
    io.open(D + 'msg_heal_noon.txt', 'w', encoding='utf-8').write(
        '12/2 昼（commit だけ）：隠れ枠ヒール 全件 heal_stale_deadlines --build → --apply（止まった分は足し算・HEAD比べ 消えた0・compact）→ check_order・画面の番人\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_heal_noon.txt', 'index.html', D + 'heal_noon_full.py', D + 'heal_noon_full.txt'])
else:
    log.write('🚨 HEAD比べで枠が消えた or 画面の番人＝commit しない（あたしが見る）\n')
log.close()
print('ok' if ok else 'stop')
