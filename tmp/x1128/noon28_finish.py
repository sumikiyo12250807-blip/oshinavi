# -*- coding: utf-8 -*-
# 昼の便の締め：画面の番人 → check_order → （通れば）ぴあの見直しの commit
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open('tmp/x1128/noon28_finish.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('$ %s rc=%d\n%s\n%s\n' % (' '.join(a), r.returncode, r.stdout[-1500:], r.stderr[-500:])); out.flush()
    return r
r1 = run(['node', 'tools/gate_badge_render.js'])
r2 = run(['node', 'tools/check_order.js'])
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout
out.write('画面の番人 %s\n' % ('描画失敗0' if ok else '🚨'))
if ok:
    m = io.open('tmp/x1128/msg_noon28s.txt', encoding='utf-8').read()
    m = m.replace('→ reconcile_pia --ids', '（HEAD比べの「消えた1」は 31234 三銃士＝一般発売2枠の名前に【ぴあ貸切公演】・飛び先が付いた分と先着先行の足し＝本当に消えた枠0）→ reconcile_pia --ids', 1)
    io.open('tmp/x1128/msg_noon28s.txt', 'w', encoding='utf-8').write(m)
    run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1128/msg_noon28s.txt', 'logs/pia_sweep_2026-11-28.md', 'tmp/x1128/noon28.txt',
         'tmp/x1128/noon28_finish.py', 'tmp/x1128/peek31234.py', 'tmp/x1128/peek31234.txt'])
    out.write(io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-400:])
out.close()
print('ok')
