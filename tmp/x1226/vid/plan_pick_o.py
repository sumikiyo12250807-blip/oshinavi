# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「お笑いは1曲目」
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
a = 'https://suno.com/song/948842c0-d65c-4428-b28b-082b06e2a06b ／ https://suno.com/song/3643c237-df1b-4b00-83fd-9ac2ee497730'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, '✅ すちこ「お笑いは1曲目」＝https://suno.com/song/948842c0-d65c-4428-b28b-082b06e2a06b（76.4秒）')
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
M = D + 'msg_pick_o.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 お笑いの曲は1曲目に決まり・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_pick_o.py'], capture_output=True).returncode)
