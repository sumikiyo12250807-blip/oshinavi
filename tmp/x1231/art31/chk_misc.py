# 直しの裏取り：キーホルダーが今も通販にあるか・新潟のドリンク代
import html, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
MAIL = re.compile(r'[\w.+-]+@[\w.-]+')
for u, w in (('https://kebabsband.shop-pro.jp/?pid=178786288', 'キーホルダー|SOLD|sold|在庫|売り切れ'), ('https://shakalabbits.com/live_information/detail/47325', 'ドリンク|DRINK|drink|新潟|1D')):
    b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
    h = b.decode('euc-jp' if b'euc-jp' in b[:2000].lower() else 'utf-8', 'replace')
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)))); print('▶', u, len(t))
    for m in list(re.finditer(w, t))[:8]: print('  ', MAIL.sub('', t[max(0, m.start() - 60):m.end() + 90]))
    time.sleep(3)
