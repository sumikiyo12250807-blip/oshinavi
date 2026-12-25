# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「ステンドグラスなら昭和みたいなとこじゃなくて賛美歌的・オルゴール・ピアノ系の方がいいんじゃない？」→ 曲の雰囲気を替えた
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
for a, b in [
    ('https://suno.com/song/cf35de6e-8dc6-42e2-825b-ebaaf4c7dc37 ／ https://suno.com/song/dc3dd41e-9406-4172-b6ac-41c44f76f31b（すちこ「気がついたら影が旅に出てたの方がいい」で歌い出しを直した分・前の2曲 4ef50f54／92d68e71 は使わない）',
     'https://suno.com/song/a1a7b4b8-6c58-4adc-8448-91ee6942bc67 ／ https://suno.com/song/a3cce31a-2f5a-40b3-9f8a-b7be8acd024e（すちこ「気がついたら影が旅に出てたの方がいい」で歌い出しを直し、「ステンドグラスなら賛美歌的・オルゴール・ピアノ系がいい」で賛美歌ふうに作り直した分・前の4曲 4ef50f54／92d68e71／cf35de6e／dc3dd41e は使わない）'),
    ('J-POP 80年代ふうシンセポップ 女性）→ 姐さんの見本', 'J-POP 賛美歌ふう・オルゴールとピアノ 女性）→ 姐さんの見本')]:
    assert s.count(a) == 1, (a[:40], s.count(a)); s = s.replace(a, b)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
M = D + 'msg_hymn.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 J-POP の曲を賛美歌ふう（オルゴールとピアノ）に作り直した・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_hymn.py'], capture_output=True).returncode)
