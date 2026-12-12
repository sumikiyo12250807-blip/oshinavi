# -*- coding: utf-8 -*-
# 主役の前の形（姐さんがしゃべる形・FC 済み）を shu01_talk.txt に取り出す（すちこが選べるように両方置く）
import subprocess, io
r = subprocess.run(['git', '-C', 'C:/Users/user/oshinavi', 'log', '--format=%H', '--', 'tmp/x1212/x/post/shu01.txt'], capture_output=True, text=True)
hs = r.stdout.split()
old = hs[-1]  # いちばん最初に記録した版＝しゃべる形
t = subprocess.run(['git', '-C', 'C:/Users/user/oshinavi', 'show', old + ':tmp/x1212/x/post/shu01.txt'], capture_output=True, text=True, encoding='utf-8').stdout
assert '＼劇団四季' in t, t[:80]
io.open('C:/Users/user/oshinavi/tmp/x1212/x/post_talk_shu01.txt', 'w', encoding='utf-8').write(t)
print('ok', old[:8], len(t))
