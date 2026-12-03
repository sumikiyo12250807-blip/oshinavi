# -*- coding: utf-8 -*-
# 作り直したあとも番人で鳴る 99件を、作り直しが空（触っていない）とそれ以外に分け、それ以外の鳴り方を数える
import io, re, collections
R = 'C:/Users/user/oshinavi/'
rep = io.open(R + 'tmp/x1203/spot/gate_td_after.txt', encoding='utf-8').read()
heal = io.open(R + 'tmp/heal_ticketdive_report.txt', encoding='utf-8').read()
empty = {int(x) for x in re.findall(r'^\s+id=(\d+) ', heal.split('--- 作り直しが空', 1)[1], re.M)} if '--- 作り直しが空' in heal else set()
blocks = re.split(r'\n(?=🚨 id=)', rep)
o = io.open(R + 'tmp/x1203/spot/td_after_kinds.txt', 'w', encoding='utf-8')
kinds = collections.Counter()
rest = []
for b in blocks:
    m = re.match(r'🚨 id=(\d+)', b)
    if not m:
        continue
    i = int(m.group(1))
    if i in empty:
        kinds['作り直しが空（触っていない）'] += 1
        continue
    rest.append(b)
    for k in set(re.findall(r'^\s+(公演名が違う|登録にだけある|公演ページにだけある|バッジの県が県名でない|[^:：\n]{2,20})[:：]', b, re.M)):
        kinds[k] += 1
o.write('%s\n\n' % dict(kinds))
o.write('\n\n'.join(x.strip() for x in rest))
o.close()
print(len(rest))
