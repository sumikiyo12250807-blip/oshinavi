# -*- coding: utf-8 -*-
# 土岡の読みの出どころを事務所のページに直す → 記録
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
p = 'tmp/x1231/vid/readings_check0104.md'
with io.open(p, encoding='utf-8') as f: s = f.read()
a = '（https://pedia.3rd-in.co.jp/wiki/春とヒコーキ ＝みんなで書く形のページ・事務所のページではまだ見ていない）'
assert a in s
s = s.replace(a, '・春とヒコーキ＝はるとひこーき（事務所タイタンのページで確認 https://www.titan-net.co.jp/talent/haruhiko/ ）')
with io.open(p, 'w', encoding='utf-8') as f: f.write(s)
m = 'tmp/x1231/vid/msg_yomi0104.txt'
with io.open(m, 'w', encoding='utf-8') as f: f.write('''12/31 朝（commit だけ）：1/4 の歌詞の読み＝春とヒコーキ 土岡を事務所のページで確認

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, p, 'tmp/x1231/vid/yomi_fix0104.py', 'tmp/x1231/yomi_stop45.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stderr[-300:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
