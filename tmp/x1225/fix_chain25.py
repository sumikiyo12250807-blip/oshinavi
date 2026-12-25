# -*- coding: utf-8 -*-
# 今夜の鎖の直し：昨夜だけの tour_add24 を外す・ぴあの見直し night25_pia を集めのあと（いちばん最後）に・commit の末尾を今の物に
import glob, io, os, re
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1225/'
p = D + 'night_chain25.py'
s = io.open(p, encoding='utf-8').read()
a = "('tmp/x1225/day/', 'tour_add24.py', []), "
b = "(D, 'night_extra25.py', ['kokuchpro'])]"
assert s.count(b) == 1
if a in s and not os.path.exists('tmp/x1225/day/tour_add24.py'):
    s = s.replace(a, ''); print('tour_add24 は今夜は無い＝外した')
if 'night25_pia.py' not in s:
    s = s.replace(b, "(D, 'night_extra25.py', ['kokuchpro']), (D, 'night25_pia.py', [])]")
io.open(p, 'w', encoding='utf-8').write(s)
for f in glob.glob(D + '*25*.py') + glob.glob(D + '*1225*.py'):
    t = io.open(f, encoding='utf-8').read()
    n = re.sub(r'Co-Authored-By: Claude Opus 5\.5 ', 'Co-Authored-By: Claude Opus 5.6 ', t)
    n = re.sub(r'https://claude\.ai/code/session_[0-9A-Za-z]+', 'https://claude.ai/code/session_01FQDm4BwKkvXoFMsA34KA3L', n)
    if n != t:
        compile(n, f, 'exec'); io.open(f, 'w', encoding='utf-8').write(n); print('末尾を直した', f)
src = io.open(p, encoding='utf-8').read()
for d, f in re.findall(r"\((D|'[^']+'), '([\w]+\.py)'", src.split('L = [')[1].split(']\nimport')[0]):
    q = (D if d == 'D' else d.strip("'")) + f
    try:
        compile(io.open(q, encoding='utf-8').read(), q, 'exec'); print('ok', q, '済みの印あり' if glob.glob(q.replace('.py', '*.cdone')) else '')
    except Exception as e:
        print('NG', q, e)
print('genre' , 'eplus_genre' in io.open(D + 'overnight_1225.py', encoding='utf-8').read(), '鍵', os.path.exists('tmp/x1112/index.lock'))
