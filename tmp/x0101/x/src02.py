# 今夜の X の材料：1/2 発売のカードの売り場のページ（TIGET・FANY・TicketDive・B.LEAGUE ほか）と公式を読む（同じサイトは4秒あける・ぴあは読まない・メールは伏せる）
import collections, concurrent.futures as F, html, io, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
D = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/x0102src/'; os.makedirs(D, exist_ok=True)
U = {'hokkaido_sticker': 'https://www.sapporo.travel/?p=125187', 'eki': 'https://kyoto.wjr-isetan.co.jp/museum/', 'usa': 'https://www.usa-j.jp/'}
for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()):
    if not any(t.get('startDate') == '2027-01-02' for t in e['tickets']): continue
    for k in ('tiget', 'fany', 'ticketdive', 'corich'):
        if (e.get('links') or {}).get(k): U[str(e['id'])] = e['links'][k]
G = collections.defaultdict(list)
for k, u in U.items(): G[urllib.parse.urlparse(u).netloc].append((k, u))
M = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]+')
def go(L):
    o = []
    for k, u in L:
        try:
            s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
            t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = re.sub(r'[ \t　]+', ' ', t); t = M.sub('（メール）', re.sub(r'\s*\n\s*', '\n', t).strip())
            io.open(D + k + '.txt', 'w', encoding='utf-8').write(u + '\n' + t); o.append((k, t))
        except Exception as x: o.append((k, 'ERR ' + str(x)[:80]))
        time.sleep(4)
    return o
with F.ThreadPoolExecutor(7) as p:
    for o in p.map(go, G.values()):
        for k, t in o:
            hit = [l for l in t.split('\n') if re.search(r'(2027[年/.-]\s*0?1[月/.-]\s*0?2|(?<!\d)0?1[/月]0?2(?!\d))', l)]
            print('###', k, len(t), t[:80].replace('\n', ' / '), '||', ' ¦ '.join(x[:90] for x in hit[:6]))
