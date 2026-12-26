# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「曲調が物悲しい感じでちょっと違う・賛美歌風な教会っぽい感じ」→ 明るい合唱とパイプオルガンで作り直し
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
for a, b in [
    ('https://suno.com/song/a1a7b4b8-6c58-4adc-8448-91ee6942bc67 ／ https://suno.com/song/a3cce31a-2f5a-40b3-9f8a-b7be8acd024e（',
     'https://suno.com/song/5a420237-a204-4649-af8d-07f47918a499 ／ https://suno.com/song/6c7add6f-81de-4329-96bc-386a25b46488（すちこ「物悲しくてちょっと違う・賛美歌風な教会っぽい感じ」→ 明るい長調・パイプオルガンと合唱で作り直した分。その前の a1a7b4b8／a3cce31a は使わない ▶ '),
    ('賛美歌ふう・オルゴールとピアノ 女性）', '明るい賛美歌・パイプオルガンと合唱 女性）')]:
    assert s.count(a) == 1, (a[:40], s.count(a)); s = s.replace(a, b)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
M = D + 'msg_church.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 J-POP の曲を明るい賛美歌（パイプオルガンと合唱）で作り直した・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_church.py'], capture_output=True).returncode)
