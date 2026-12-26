# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「なんだかよくわからなくなってきた　ゴスペル風にして」→ ゴスペルで作り直し
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
for a, b in [
    ('https://suno.com/song/5a420237-a204-4649-af8d-07f47918a499 ／ https://suno.com/song/6c7add6f-81de-4329-96bc-386a25b46488（',
     '題名「影の冬休み（ゴスペル）」 https://suno.com/song/d1dbf385-a4e9-4731-92f1-f1cb2c10a13d ／ https://suno.com/song/42c6b1b5-e23e-4068-87af-1f9f8d292199（すちこ「ゴスペル風にして」で作り直した分・題名に（ゴスペル）が無い「影の冬休み」は全部使わない。前の 5a420237／6c7add6f は賛美歌ふう ▶ '),
    ('明るい賛美歌・パイプオルガンと合唱 女性）', 'ゴスペル 女性）')]:
    assert s.count(a) == 1, (a[:40], s.count(a)); s = s.replace(a, b)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
M = D + 'msg_gospel.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 J-POP の曲をゴスペルふうで作り直した・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_gospel.py'], capture_output=True).returncode)
