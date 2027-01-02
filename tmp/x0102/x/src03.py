# 今夜の X の材料：1/3 発売のカードの売り場のページと公式を読む（同じサイトは3秒あける・ぴあと Bリーグは読まない・メールは伏せる）
import collections, concurrent.futures as F, html, io, json, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
D = 'C:/Users/user/AppData/Local/Temp/claude/s/325036376371/scratchpad/x0103src/'; os.makedirs(D, exist_ok=True)
U = {}
WANT = {68431, 70935, 71898, 55530, 69358, 75067, 71424, 73425, 74031, 51842, 67013, 27856, 63966, 73777, 74807, 73790, 70730, 71236, 73962, 64487, 72566, 66442, 74892, 63930, 68193, 71769}
for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()):
    if e['id'] not in WANT: continue
    us = [v for v in (e.get('links') or {}).values() if v] + [t['url'] for t in e['tickets'] if t.get('url') and t.get('startDate') == '2027-01-03']
    print(e['id'], '|', e['artist'][:80], '|', e['name'][:80], '|', e['dateLabel'], '|', e['venue'][:60], '|', list(dict.fromkeys(us))[:3])
    for t in e['tickets']:
        if t.get('startDate') == '2027-01-03': print('     ', t['type'][:150])
    u = [x for x in us if 'pia.jp' not in x and 'bleague' not in x]
    if u: U[str(e['id'])] = u[-1]
G = collections.defaultdict(list)
for k, u in U.items(): G[urllib.parse.urlparse(u).netloc].append((k, u))
M = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]+')
SK = re.compile('電子チケット|身分証|プロフィール|インストール|携帯電話|払戻|ご了承|FAQ|アプリ|禁止|ご案内|利用料|手数料|コピー|HTML|iframe|ログイン|プライバシー')
def go(L):
    o = []
    for k, u in L:
        try:
            s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
            t = html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S))); t = M.sub('（メール）', re.sub(r'\s*\n\s*', '\n', re.sub(r'[ \t　]+', ' ', t)).strip())
            io.open(D + k + '.txt', 'w', encoding='utf-8').write(u + '\n' + t)
            i = max(t.rfind('\nクリア\n検索\n'), t.find('\nイベント詳細\n'), 0); o.append((k, u, ' / '.join(l for l in t[i:].split('\n') if l.strip() and not SK.search(l))[:1500]))
        except Exception as x: o.append((k, u, 'ERR ' + str(x)[:80]))
        time.sleep(3)
    return o
with F.ThreadPoolExecutor(7) as p:
    for o in p.map(go, G.values()):
        for k, u, t in o: print('\n###', k, u, '\n', t)
