# -*- coding: utf-8 -*-
# 候補の売り場のページを1枚ずつ開いて、発売時刻と名前の読みのまわりを出す（読むだけ・2秒あける）＋ここ数日のお話の行
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1230/vid/src0103.py', encoding='utf-8').read()
a = s.index('for i in ('); b = s.index('):', a) + 2
s = s[:a] + 'for i in (74131, 74135, 74136, 72876, 68465, 73817, 71693, 73489, 71508, 72659, 70648, 73476, 73814, 65884):' + s[b:]
s = s.replace("'2027-01-03'", "'2027-01-04'").replace('0?3)(?!', '0?4)(?!').replace('0?3|', '0?4|')
exec(compile(s, 'see', 'exec'))
import glob
for f in sorted(glob.glob('tmp/x12[23]*/vid/suno_*j.txt')):
    L = [l for l in io.open(f, encoding='utf-8').read().split('\n')]
    k = L.index('[Pre-Chorus]') if '[Pre-Chorus]' in L else 0
    print('お話', f[4:], '|', L[1], '|', L[k + 1])
