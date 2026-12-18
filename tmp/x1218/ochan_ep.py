# -*- coding: utf-8 -*-
# 12/18 おっちゃんの抜き打ち：e+ の当日券の締切を生のページで見る（写しは残さない）
import re, html, time, urllib.request, sys
sys.stdout.reconfigure(encoding='utf-8')
for u in ('https://eplus.jp/sf/detail/4616830001-P0030001P021001', 'https://eplus.jp/sf/detail/4602730001-P0030001P021001'):
    h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', h)))
    t = re.sub(r'\s+', ' ', t)
    print('#####', u)
    for m in re.finditer(r'受付期間.{0,160}', t):
        print('  ', m.group(0))
    time.sleep(3)
