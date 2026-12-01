# -*- coding: utf-8 -*-
# 672 The Novembers 東京 12/2（ぴあ「この公演は延期になりました」）を、直した pia_soldout_sweep で外す＋結果を確かめて commit
#   今日の見直しの記録は別名で守って戻す・この回の記録は _cancel2.md
import io, os, shutil, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1201/'
LK = 'tmp/x1112/index.lock'
LOG = 'logs/pia_sweep_2026-12-01.md'
SAVE = 'logs/pia_sweep_2026-12-01_keep.md'
out = io.open(D + 'cancel_fix2.txt', 'w', encoding='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:90], r.returncode, r.stdout[-2500:], r.stderr[-1200:])); out.flush()
    return r.stdout
shutil.copy2(LOG, SAVE)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'cancel_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    run(['tools/pia_soldout_sweep.py', '--ids', '672', '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
shutil.copy2(LOG, 'logs/pia_sweep_2026-12-01_cancel2.md')
shutil.move(SAVE, LOG)
s = io.open('logs/pia_sweep_2026-12-01_cancel2.md', encoding='utf-8').read()
out.write(s.split('## 🚫', 1)[1].split('\n## ', 1)[0] if '## 🚫' in s else '🚫 の欄なし\n')
hc = run(['tmp/heal_head_compare_1805.py'])
rd = run(['tools/gate_badge_render.js'])
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = '描画失敗0' in rd and h.count('\r\r\n') == 0 and 'id672' in hc and '枠が消えたエントリ 1件' in hc
out.write('CRCRLF %d ok=%s\n' % (h.count('\r\r\n'), ok))
if ok:
    io.open(D + 'msg_cancel2.txt', 'w', encoding='utf-8').write(
        '12/1 夜（commit だけ・夜の push で公開）：すちこ「他に中止がないか見回って」＝売り場の記録とカードを「中止・延期」で洗った\n'
        '- 672 The Novembers 東京 12/2＝ぴあ「この公演は延期になりました」（11/24 から記録に出ていた）なのに〜12/1 23:59 の枠が買える形で出ていた → 枠を外した\n'
        '- pia_soldout_sweep の 🚫 欄に「延期」も入れた（その日の公演は無い・振替日は売り場に出た時に取りこぼしで拾う）\n'
        '- ほか（2195 レトロリロン 大阪 11/3・8396 Billyrrom 香川/広島・3891 THE MODS 福岡）は締切が過ぎて表示なし・32520 は振替公演そのもの（tmp/x1201/cancel_scan2.txt）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_cancel2.txt', 'tools/pia_soldout_sweep.py', 'logs/pia_sweep_2026-12-01_cancel2.md', D + 'cancel_scan2.py', D + 'cancel_scan2.txt', D + 'cancel_fix2.py', D + 'cancel_fix2.txt'])
out.close()
print('ok' if ok else 'stop')
