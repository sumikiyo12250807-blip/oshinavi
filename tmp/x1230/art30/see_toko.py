# 所沢 1/17 15:00 のイープラスのページの、受付の所の文字を見る
import re, sys, urllib.request, html
sys.stdout.reconfigure(encoding='utf-8')
u = 'https://eplus.jp/sf/detail/0834340001-P0030136P021002'
h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h))))
for k in ('受付中', '予定枚数終了', '残りわずか', '受付は終了', '開演', '申込み'):
    for m in list(re.finditer(k, t))[:4]:
        print(k, '｜', t[max(0, m.start() - 70):m.end() + 50])
