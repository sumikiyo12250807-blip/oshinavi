# -*- coding: utf-8 -*-
# 12/26 朝 ゴスペル1回目は機械の聞き取りで「ゴスペルらしさ 2/10」→ 強めて作り直した「影の冬休み（ゴスペル2）」
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
a = '題名「影の冬休み（ゴスペル）」 https://suno.com/song/d1dbf385-a4e9-4731-92f1-f1cb2c10a13d ／ https://suno.com/song/42c6b1b5-e23e-4068-87af-1f9f8d292199（すちこ「ゴスペル風にして」で作り直した分・題名に（ゴスペル）が無い「影の冬休み」は全部使わない。'
b = '題名「影の冬休み（ゴスペル2）」 https://suno.com/song/462194bd-b168-4c74-85d1-680310fb08ad ／ https://suno.com/song/b38396cc-7d11-4575-b1d5-2894bcb7d59d（すちこ「ゴスペル風にして」で作り直した分・題名に（ゴスペル2）が無い「影の冬休み」は全部使わない＝1回目のゴスペル d1dbf385／42c6b1b5 は聞き取りでゴスペルらしさ 2/10。'
assert s.count(a) == 1, s.count(a)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s.replace(a, b))
M = D + 'msg_gospel2.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 J-POP の曲をゴスペルらしさを強めて作り直した・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_gospel2.py'], capture_output=True).returncode)
