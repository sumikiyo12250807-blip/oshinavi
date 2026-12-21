# -*- coding: utf-8 -*-
# 69919 センダイガールズ ぴあの生の HTML で販売状況を読む（WebFetch は受付終了を読み違えることがある）
import re, urllib.request
h = urllib.request.urlopen(urllib.request.Request('https://t.pia.jp/pia/event/event.do?eventCd=2692103', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
for k in ['予定枚数終了', '販売中', '受付中', '発売中', '受付終了', '販売終了', 'ticketSalesStatus', 'Status']:
    for m in list(re.finditer(k, h))[:3]:
        print(k, '|', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h[max(0, m.start() - 300):m.end() + 200]))[:400])
