# 今夜の X の材料：売り場・公式のページの文を取る（同じサイトは3秒あける・サイトごとに並べる・ぴあは読まない）
import collections, concurrent.futures as F, html, io, json, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
D = 'tmp/x1230/x/src/'; os.makedirs(D, exist_ok=True)
for e in E:
    if e['id'] in (68467, 69749, 70983, 73860, 64887, 68889): print(e['id'], json.dumps(e.get('links'), ensure_ascii=False)[:400])
U = {'plan9': 'https://ticket.fany.lol/reception/78707/62330', 'edge': 'https://ticket.fany.lol/reception/79804/63325', 'egui': 'https://ticket.fany.lol/reception/79641/63247',
     'jock': 'https://ticket.fany.lol/reception/81072/63852', 'yatte': 'https://ticket.fany.lol/reception/80830/63772', 'bonchi': 'https://ticket.fany.lol/reception/81082/63854',
     'aqua': 'https://www.aqua-park.jp/aqua/', 'aqua_top': 'https://www.aqua-park.jp/', 'basara': 'https://www.ticketpay.jp/booking/?event_id=66222',
     'usami': 'https://ticketdive.com/event/usamiBD_2027', 'mazi': 'https://ticketdive.com/event/mazisupe6thanniversary', 'kitty': 'https://ticketdive.com/event/kittyz_vol2', 'vil': 'https://ticketdive.com/event/270122v',
     'wacha': 'https://tiget.net/events/548592', 'devour': 'https://tiget.net/events/545540', 'okawa': 'https://tiget.net/events/550717', 'holidays': 'https://tiget.net/events/550768', 'risky': 'https://tiget.net/events/550894', 'sugar': 'https://tiget.net/events/550990',
     'kuchi': 'https://stage.corich.jp/stage/528161', 'pcm': 'https://eplus.jp/sf/detail/4650610001-P0030001P021001', 'novem': 'https://the-novembers.com/', 'novem_live': 'https://the-novembers.com/live/', 'ice': 'https://iceribbon.com/'}
G = collections.defaultdict(list)
for k, u in U.items(): G[urllib.parse.urlparse(u).netloc].append((k, u))
def go(L):
    o = []
    for k, u in L:
        try:
            s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
            t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = re.sub(r'[ \t　]+', ' ', t); t = re.sub(r'\s*\n\s*', '\n', t).strip()
            io.open(D + k + '.txt', 'w', encoding='utf-8').write(u + '\n' + t); o.append('%s %d字' % (k, len(t)))
        except Exception as x: o.append('%s ERR %s' % (k, str(x)[:60]))
        time.sleep(3)
    return o
with F.ThreadPoolExecutor(8) as p:
    for o in p.map(go, G.values()): print(' / '.join(o))
