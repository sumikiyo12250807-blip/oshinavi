# -*- coding: utf-8 -*-
# 12/18 昼：noon18 が終わってから（ぴあを同時に2本読まない）全体の隠れ枠ヒール
#  heal_stale_deadlines --build → --apply（安全弁で止まった分は足し算）→ HEAD比べ → compact → check_order → 画面の番人 → commit だけ
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1218/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'after_noon_heal.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:80], r.returncode))
    return r.returncode, t
while not os.path.exists(D + 'noon18.done') and not os.path.exists(D + 'left18_go.flag'):   # 12/18 夜 noon18 は止められた＝left18 が旗を立てて呼ぶ
    time.sleep(60)
W('noon18 おわり＝始める')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'after_noon_heal'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
ok = True
try:
    run(['tools/heal_stale_deadlines.py', '--build'], 'anh_build.txt')
    rc, t = run(['tools/heal_stale_deadlines.py', '--apply'], 'anh_apply.txt')
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('止まった %d' % len(b))
            run(['tools/heal_union_stale.py', '--apply'], 'anh_union.txt')
    rc, hc = run(['tmp/heal_head_compare_1805.py'], 'anh_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    ok = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'anh_compact.txt')
finally:
    os.remove(LK)
rc, co = run(['tools/check_order.js'], 'anh_order.txt')
W('check_order rc %d' % rc)
rc2, rd = run(['tools/gate_badge_render.js'], 'anh_render.txt')
ok = ok and '描画失敗0' in rd
W('画面の番人 %s' % ('描画失敗0' if '描画失敗0' in rd else '🚨'))
if ok:
    io.open(D + 'msg_anh.txt', 'w', encoding='utf-8').write('12/18 昼のあと（commit だけ）：全体の隠れ枠ヒール heal_stale_deadlines --build → --apply（止まった分は足し算・HEAD比べ・compact）→ check_order・画面の番人\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49eKknHJVHZ1UVTePV\n')
    run(['tmp/x1112/commit.py', D + 'msg_anh.txt', D + 'after_noon_heal.txt'], 'anh_commit.txt')
else:
    W('🚨 枠が消えた or 描画失敗＝commit しない（あたしが見る）')
W('おわり')
