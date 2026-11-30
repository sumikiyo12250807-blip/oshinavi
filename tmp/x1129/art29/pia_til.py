# -*- coding: utf-8 -*-
# This is LAST のぴあのまとめ b2666138 を1回だけ読み、受付の名前・期間・抽選の文字を数える（写しは残さない）
import re, sys, urllib.request, html
sys.stdout.reconfigure(encoding='utf-8')
u = 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2666138'
req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
s = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
t = re.sub(r'<[^>]+>', ' ', s)
t = html.unescape(re.sub(r'\s+', ' ', t))
print('長さ', len(s), '| 抽選', t.count('抽選'), '| 11/30', t.count('11/30'), '| 11月30日', t.count('11月30日'), '| 12/23', t.count('12/23'), '| 福岡', t.count('福岡'))
for m in re.finditer(r'(受付期間|販売期間|プレリザーブ|先行|一般発売)', t):
    print('…', t[max(0, m.start() - 40):m.start() + 90])
    if m.start() > 0 and len(t) and m.start() > 60000:
        break
