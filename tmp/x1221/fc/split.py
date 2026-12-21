# -*- coding: utf-8 -*-
# 12/21(月) 10:37 ファンクラブの見回り：表を係2人に半分ずつ（x1214/fc/split.py の形・頼み書きは 12/14 のものを写す）
import io, json, os
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/fc/'
W = json.load(io.open('.claude/state/fc_watchlist.json', encoding='utf-8'))
rows = list(W.values())
h = (len(rows) + 1) // 2
json.dump(rows[:h], io.open(D + 'half_A.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(rows[h:], io.open(D + 'half_B.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
t = io.open('tmp/x1214/fc/prompt_A.md', encoding='utf-8').read()
t = t.replace('tmp/x1214/fc/', 'tmp/x1221/fc/').replace('12/14 朝', '12/21 朝').replace('2026-12-14', '2026-12-21')
t = t.replace('今日（12/14）か明日（12/15）', '今日（12/21）か明日（12/22）')
import re
t = re.sub(r'half_A\.json の組（\d+組）', 'half_{HALF}.json の組（{N}組）', t)
t = t.replace('found_A.json', 'found_{HALF}.json').replace('A_seen.txt', '{HALF}_seen.txt').replace('係 A', '係 {HALF}')
assert 'x1214' not in t and '12/14' not in t, [l for l in t.splitlines() if 'x1214' in l or '12/14' in l]
for H, n in (('A', h), ('B', len(rows) - h)):
    io.open(D + 'prompt_%s.md' % H, 'w', encoding='utf-8').write(t.replace('{HALF}', H).replace('{N}', str(n)))
for f in ('mk_verify.py', 'fc_apply14.py', 'inject_fc.py'):
    s = io.open('tmp/x1214/fc/' + f, encoding='utf-8').read()
    s = s.replace('x1214/fc', 'x1221/fc').replace('12/14', '12/21').replace('2026-12-14', '2026-12-21').replace('fc_apply14', 'fc_apply21')
    io.open(D + f.replace('14', '21'), 'w', encoding='utf-8', newline='').write(s)
print('A', h, 'B', len(rows) - h)
