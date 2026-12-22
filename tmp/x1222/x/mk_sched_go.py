# -*- coding: utf-8 -*-
# 12/23 発売の X 5本（トレンド＋まとめ3＋主役）：x1207 の mk_sched.py を写して5本に・19:31 から15分おき・動画は mat02 お笑い・mat03 J-POP
import io, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/tmp/x1207/x/mk_sched.py', encoding='utf-8').read()
s = s.replace("X = R + 'tmp/x1207/x/'", "X = R + 'tmp/x1222/x/'")
s = s.replace(".replace('tmp/x1204/x/', 'tmp/x1207/x/')", ".replace('tmp/x1204/x/', 'tmp/x1222/x/')")
s = s.replace("[['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v'], ['shu01', '20', '16']]",
              "[['tre01', '19', '31'], ['mat01', '19', '46'], ['mat02', '20', '01', 'v'], ['mat03', '20', '16', 'v'], ['shu01', '20', '31']]")
s = s.replace('matome1208x', 'matome1223x').replace('oshinavi_1208_', 'oshinavi_1223_')
assert 'x1207' not in s and 'oshinavi_1208' not in s and 'matome1208' not in s and "'tre01', '19', '31'" in s
exec(compile(s, 'sched', 'exec'))
A = "document.querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
B = "(document.querySelector('[role=\"dialog\"]')||document).querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
for f in glob.glob('C:/Users/user/oshinavi/tmp/x1222/x/js_*.txt'):
    j = io.open(f, encoding='utf-8').read()
    if A in j:
        io.open(f, 'w', encoding='utf-8').write(j.replace(A, B))
    print(f[-14:], 'dialog' in j.replace(A, B))
