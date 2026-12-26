# -*- coding: utf-8 -*-
# e+ の hololive 8th fes. 視聴券 4ページ＝どのステージか
import re, time, urllib.request
for p in ('P0030058', 'P0030059', 'P0030060', 'P0030061'):
    u = 'https://eplus.jp/sf/detail/3137530009-%sP021001' % p
    try:
        h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)))
        print(p, re.findall(r'<title>(.*?)</title>', h, re.S)[:1], re.findall(r'〈?<?hololive (?:Dreams )?STAGE\d?', t)[:3], re.findall(r'2027/3/1\d[^ ]* ?[^ ]* ?(?:開演)? ?[\d:]*', t)[:2], re.findall(r'受付期間.{0,60}', t)[:1])
    except Exception as e:
        print(p, 'NG', e)
    time.sleep(3)
