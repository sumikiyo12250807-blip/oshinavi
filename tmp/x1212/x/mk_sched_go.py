# -*- coding: utf-8 -*-
# 12/13 発売の X 4本：x1207 の mk_sched.py を写す（始まりの時刻を引数で・15分おき・動画は mat02 お笑い・mat03 J-POP）
#   使い方: python mk_sched_go.py 19 31  → 19:31・19:46・20:01・20:16
import io, sys
h0, m0 = int(sys.argv[1]), int(sys.argv[2])
T = []
for i in range(4):
    t = h0 * 60 + m0 + 15 * i
    T.append(('%02d' % (t // 60), '%02d' % (t % 60)))
s = io.open('C:/Users/user/oshinavi/tmp/x1207/x/mk_sched.py', encoding='utf-8').read()
s = s.replace("X = R + 'tmp/x1207/x/'", "X = R + 'tmp/x1212/x/'")
s = s.replace(".replace('tmp/x1204/x/', 'tmp/x1207/x/')", ".replace('tmp/x1204/x/', 'tmp/x1212/x/')")
s = s.replace("[['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v'], ['shu01', '20', '16']]",
              "[['mat01', '%s', '%s'], ['mat02', '%s', '%s', 'v'], ['mat03', '%s', '%s', 'v'], ['shu01', '%s', '%s']]" % (T[0] + T[1] + T[2] + T[3]))
s = s.replace('matome1208x', 'matome1213x').replace('oshinavi_1208_', 'oshinavi_1213_')
assert 'x1207' not in s and 'oshinavi_1208' not in s and 'matome1208' not in s and "'mat01', '%s'" % T[0][0] in s
exec(compile(s, 'sched', 'exec'))
