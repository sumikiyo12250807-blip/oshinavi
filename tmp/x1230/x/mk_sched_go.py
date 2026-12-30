# -*- coding: utf-8 -*-
# 12/31 発売の X 3本の予約の道具を作るだけ（X は開かない・押さない）。🚨予約はすちこの OK のあと
#  順番＝mat01 19:31 → mat02 19:46（お笑い動画）→ mat03 20:01（J-POP動画）。時刻が過ぎていたら変えて作り直す
import glob, io, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/tmp/x1207/x/mk_sched.py', encoding='utf-8').read()
s = s.replace("X = R + 'tmp/x1207/x/'", "X = R + 'tmp/x1230/x/'")
s = s.replace(".replace('tmp/x1204/x/', 'tmp/x1207/x/')", ".replace('tmp/x1204/x/', 'tmp/x1230/x/')")
s = s.replace('matome1208x', 'matome1231x').replace('oshinavi_1208_', 'oshinavi_1231_')
old = "[['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v'], ['shu01', '20', '16']]"
assert old in s
s = s.replace(old, "[['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v']]")
assert 'x1207' not in s and '1208' not in s
exec(compile(s, 'sched', 'exec'))
A = "document.querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
B = "(document.querySelector('[role=\"dialog\"]')||document).querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
for f in glob.glob('C:/Users/user/oshinavi/tmp/x1230/x/js_*.txt'):
    j = io.open(f, encoding='utf-8').read()
    if A in j and B not in j:
        j = j.replace(A, B)
        io.open(f, 'w', encoding='utf-8').write(j)
    print(f[-14:], B in j)
