# -*- coding: utf-8 -*-
# 総ざらいで OSHINAVI に無いと出た eventCd の、ぴあの一覧の前後の行（公演名・公演日・状態・発売日）を書き出す
import io, os, glob, re
os.chdir('C:/Users/user/oshinavi')
MISS = ['2629072', '2636449', '2634740', '2637124', '2641301', '2641416', '2644603', '2645657', '2690392']
idx = io.open('index.html', encoding='utf-8').read()
o = io.open('tmp/x1205/x/kw_miss.txt', 'w', encoding='utf-8')
seen = set()
for f in glob.glob('tmp/x1205/x/kw_*.txt'):
    if f.endswith(('kw_sweep.txt', 'kw_miss.txt')):
        continue
    L = io.open(f, encoding='utf-8').read().splitlines()
    for i, l in enumerate(L):
        for cd in MISS:
            if cd in l and cd not in seen:
                seen.add(cd)
                o.write('##### %s（他の形で OSHINAVI にある？ %s）\n' % (cd, cd in idx))
                j = i
                while j > 0 and not L[j - 1].strip() == '' and i - j < 12:
                    j -= 1
                o.write('\n'.join(L[j:i + 6]) + '\n\n')
o.close()
print(len(seen))
