# おっちゃんのお知らせ4件を公式の公開ページで読む（写しは残さない・メールは伏せる）
import html, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
U = [('https://event.1242.com/events/clpc-budokan/', r'先行|受付|開演|出演'), ('https://colorful-peach-official-fanclub.com/s/n199/ticket/detail/ticket_261227', r'受付|開演|会場|先行'),
     ('https://www.singliketalking.jp/news/359880', r'受付|開演|NHK|出演|次'), ('https://atashi-shuka.bitfan.id/contents/486901', r'受付|開演|最速|先行'), ('https://atashi-shuka.bitfan.id/contents/487133', r'受付|開演|先行'),
     ('https://www.upfc.jp/helloproject/news_detail.php?%40uid=G9RKPrUePYjpxGK3', r'販売|配信|視聴|公演')]
for u, w in U:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40); h = r.read(); cs = r.headers.get_content_charset() or 'utf-8'; h = h.decode(cs, 'replace')
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', h)))); t = re.sub(r'[\w.+-]+@[\w.-]+\.\w+', '(メール)', t)
        i = re.search(w, t); print('\n##', u, len(t), '|', (re.search(r'<title>(.*?)</title>', h, re.S) or ['', ''])[1].strip()[:100]); print(t[max(0, (i.start() if i else 0) - 300):][:3200])
    except Exception as x: print('\n##', u, 'よめない', x)
    time.sleep(3)
