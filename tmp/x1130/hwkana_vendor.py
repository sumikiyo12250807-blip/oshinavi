# -*- coding: utf-8 -*-
# 半角カナのカードを売り場ごとに数える（どの組み立ての道具を直すか）
import io, re, sys, collections
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
HW = re.compile('[\uff61-\uff9f]')
cnt = collections.Counter(); where = collections.Counter()
for e in E:
    f = [k for k in ('name', 'artist', 'venue', 'dateLabel') if HW.search(e.get(k) or '')] + (['枠'] if any(HW.search(t.get('type') or '') for t in e.get('tickets') or []) else [])
    if not f:
        continue
    l = e.get('links') or {}
    us = ' '.join(str(v) for v in l.values() if v) + ' ' + ' '.join(t.get('url') or '' for t in e.get('tickets') or [])
    v = 'fany' if 'fany' in us else 'tiget' if 'tiget' in us else 'zaiko' if 'zaiko' in us else 'pia' if 'pia.jp' in us else 'eplus' if 'eplus' in us else 'rakuten' if 'rakuten' in us else 'ticketpay' if 'ticketpay' in us else 'livepocket' if 'livepocket' in us else 'other'
    cnt[v] += 1
    for x in f:
        where[(v, x)] += 1
io.open('C:/Users/user/oshinavi/tmp/x1130/hwkana_vendor.txt', 'w', encoding='utf-8').write('%s\n%s\n' % (cnt.most_common(), where.most_common()))
print(cnt.most_common())
