# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「気がついたら影が旅に出てたの方がいい」→ J-POP の歌い出しを直す
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a, s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub(D + 'mk_lyrics1230.py', [('あさ おきたら わたしの かげが たびに でちゃってたの', 'きがついたら わたしの かげが たびに でてたの')])
sub(D + 'mk_plan1230.py', [('朝、ねえさんの足もとに影がない', '気がついたら、ねえさんの足もとに影がない')])
for f in ('mk_lyrics1230.py', 'mk_plan1230.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    assert r.returncode == 0, r.stderr[-800:]
print(io.open(D + 'lyrics1230_check.txt', encoding='utf-8').read()[-12:])
print(io.open(D + 'suno_jpop_1230.txt', encoding='utf-8').read()[:60])
assert 'でちゃってた' not in io.open(D + 'plan1230.html', encoding='utf-8').read()
sub('plan.md', [('https://suno.com/song/4ef50f54-82d6-47d4-8b47-746498574b71 ／ https://suno.com/song/92d68e71-52da-4304-b8ff-61ca78374183',
  'https://suno.com/song/cf35de6e-8dc6-42e2-825b-ebaaf4c7dc37 ／ https://suno.com/song/dc3dd41e-9406-4172-b6ac-41c44f76f31b（すちこ「気がついたら影が旅に出てたの方がいい」で歌い出しを直した分・前の2曲 4ef50f54／92d68e71 は使わない）')])
M = D + 'msg_kage.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 J-POP の歌い出しを「気がついたら影が旅に出てたの」に直した・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
fs = ['plan.md'] + [D + f for f in ('fix_kage.py', 'mk_lyrics1230.py', 'mk_plan1230.py', 'lyrics1230.py', 'lyrics1230_check.txt', 'plan1230.html', 'suno_jpop_1230.txt', 'suno_jpop_1230j.txt')]
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M] + fs, capture_output=True).returncode)
