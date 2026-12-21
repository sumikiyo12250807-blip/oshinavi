# -*- coding: utf-8 -*-
# 12/21 夕：HEAD比べ → 画面の番人 → 通ったら commit（ぴあの見直しの heal・2件は元に戻した）
import io, os, sys, subprocess
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return r.stdout + r.stderr
hc = run(['tmp/heal_head_compare_1805.py'])
print(hc.strip().splitlines()[-1])
rd = run(['tools/gate_badge_render.js'])
print('描画失敗0' in rd)
if '枠が消えたエントリ 0件' in hc and '描画失敗0' in rd:
    io.open('tmp/x1221/msg_sw21.txt', 'w', encoding='utf-8').write(
        '12/21 夕（commit だけ・夜の push に乗せる）：ぴあの見直し 組0（1890件）＝売り切れの印 42枠・出演者 9件・取りこぼし 74件を heal --ids（止まった 27件は足し算）'
        '／9126 浮世絵木版画・36105 ASKA はぴあのページの読みがおかしく枠が減ったので元の枠に戻した（HEAD比べ 0件）'
        '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
    print(run(['tmp/x1112/commit.py', 'tmp/x1221/msg_sw21.txt', 'index.html', 'tmp/x1221/restore_sw21.py', 'tmp/x1221/commit_sw21.py', 'tmp/x1221/noon21.txt'])[-300:])
