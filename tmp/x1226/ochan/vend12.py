# -*- coding: utf-8 -*-
# 抜き打ちの残り12件の売り場ページを読む（読むだけ・index.html は触らない）。0:30 より前は動かない
#  python vend12.py         … FANY・e+・TIGET・TicketDive を売り場ごとに1本ずつ同時に（同じ売り場は3秒おき）
#  python vend12.py pia     … ぴあだけ（🚨夜通しの鎖がぴあを読んでいない時だけ）
import datetime, html, io, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
if not 0 <= datetime.datetime.now().hour < 17 or datetime.datetime.now().time() < datetime.time(0, 30):
    sys.exit('売り場は 0:30 から')
O = 'C:/Users/user/oshinavi/tmp/x1226/ochan/ven/'; os.makedirs(O, exist_ok=True)
E = 'https://eplus.jp/sf/detail/'
S = {
 'fany': ['https://ticket.fany.lol/reception/76438/60688', 'https://ticket.fany.lol/reception/76442/60690'],
 'eplus': [E + x for x in ('4447350001-P0030004P021001', '4447350001-P0030004P021002', '1426670001-P0030023P021001', '1426670001-P0030026P021001',
           '0146610001-P0030888P021001', '0146610001-P0030890P021001', '0146610001-P0030887P021001', '3950350001-P0030022P021001',
           '4624300001-P0030001P021001', '3603670001-P0030009P021002')],
 'tiget': ['https://tiget.net/events/537203'],
 'ticketdive': ['https://ticketdive.com/event/twintailfes2027'],
}
P = 'https://t.pia.jp/pia/event/event.do?event'
if sys.argv[1:] == ['pia']:
    S = {'pia': [P + 'Cd=2631907', P + 'BundleCd=b2671025', P + 'BundleCd=b2671928', P + 'Cd=2638164', P + 'Cd=2690095', P + 'Cd=2691462', P + 'Cd=2690314']}
def one(k):
    r = []
    for i, u in enumerate(S[k]):
        if i: time.sleep(3)
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read().decode('utf-8', 'replace')
            io.open(O + '%s_%d.html' % (k, i), 'w', encoding='utf-8').write(b)
            t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', b)
            t = '\n'.join(x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', t)).splitlines() if x.strip())
            io.open(O + '%s_%d.txt' % (k, i), 'w', encoding='utf-8').write(u + '\n' + t)
            hit = [x for x in t.splitlines() if re.search(r'\d{1,2}[:：]\d{2}|\d月\d|受付|予定|終了|発売|会場|出演|開演', x)]
            r.append('##### %s\n%s' % (u, '\n'.join(hit[:45])[:1800]))
        except Exception as e:
            r.append('##### %s 読めない %r' % (u, e))
    return '\n'.join(r)
with ThreadPoolExecutor(4) as ex:
    for x in ex.map(one, S):
        print(x)
