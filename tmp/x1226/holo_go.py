# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
for f in ('tmp/x1226/holo_merge.py', 'tmp/x1226/vid/mk_lines_p1230.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-300:], r.stderr[-500:])
    if r.returncode:
        sys.exit(1)
M = 'tmp/x1226/msg_holo.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：hololive 8th fes. 配信の2枚を1枚に（72687・回別のページへ飛ぶ）・Gemini の日替わりの点検・12/30 J-POP の曲と字幕の時間・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
fs = ['index.html', 'plan.md', 'logs/removed_2026-12-26.md', 'tmp/x1226/holo_merge.py', 'tmp/x1226/holo_go.py', 'tmp/x1226/see_holo.py', 'tmp/x1226/vid/mk_lines_p1230.py', 'tmp/x1226/vid/lines_p1230.json']
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M] + fs, capture_output=True).returncode)
