# 今夜の X の材料：売り場・公式のページの文を取る（同じサイトは4秒あける・ぴあは読まない・メールは伏せる）
import collections, concurrent.futures as F, html, io, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/657045585749/scratchpad/x0101src/'; os.makedirs(D, exist_ok=True)
U = {'jaaf': 'https://www.jaaf.or.jp/jch/111/ticket/', 'onefive': 'https://onefive-web.jp/news/detail.php?id=1138108', 'shimatani': 'https://eplus.jp/sf/detail/4094430001-P0030003P021001',
     'yuinote': 'https://eplus.jp/sf/detail/4654100001-P0030001P021004', 'ajirock': 'https://tiget.net/events/550805', 'mochi': 'https://tiget.net/events/538423', 'kuji': 'https://tiget.net/events/545676', 'yomatsuri': 'https://tiget.net/events/545756', 'makenashi': 'https://tiget.net/events/551073',
     'ngk': 'https://ticket.fany.lol/event/detail/12885', 'ngk2': 'https://ticket.fany.lol/event/detail/12884', 'hh': 'https://ticket.fany.lol/event/detail/24526', 'zundoko': 'https://ticket.fany.lol/event/detail/25021', 'shinkigeki': 'https://ticket.fany.lol/event/detail/25100', 'nmb': 'https://ticket.fany.lol/event/detail/25022',
     'island': 'https://ticketdive.com/event/iDLAND202701241', 'momoiro': 'https://ticketdive.com/event/270104ykhm', 'camping': 'https://www.osaka-camping.com/', 'nhk': 'https://www.nhk.jp/p/kouhaku/ts/8K6N5Q5JYJ/'}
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
with F.ThreadPoolExecutor(6) as p:
    for o in p.map(go, G.values()):
        for k, t in o: print('\n########', k, len(t)); print(t[:1500].replace('\n', ' / '))
