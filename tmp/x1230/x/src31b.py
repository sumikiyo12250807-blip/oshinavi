# 材料の残り：公演のくわしい所だけ抜き出す＋水族館のお正月のページ（読むだけ）
import html, io, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1230/x/src/'
def cut(k, a, n):
    t = io.open(D + k + '.txt', encoding='utf-8').read().replace('\n', ' ⏎ ')
    i = max(t.find(a), 0); print('=== %s\n%s\n' % (k, t[i:i + n]))
for k in ('edge', 'egui', 'jock', 'yatte', 'bonchi'): cut(k, '先着販売' if k != 'jock' else '抽選', 1500)
for k in ('mazi', 'kitty', 'vil'): cut(k, '公演日時', 1500)
for k in ('wacha', 'devour', 'holidays', 'risky', 'sugar'): cut(k, '出演', 1300)
def get(u):
    s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
    return s
s = get('https://www.aqua-park.jp/aqua/')
L = []
for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', s, flags=re.S):
    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(2))).strip()
    if re.search('お正月|学割|営業時間|アトラクション', t): L.append((urllib.parse.urljoin('https://www.aqua-park.jp/aqua/', m.group(1)), t[:60]))
print(L)
for u in list(dict.fromkeys(x[0] for x in L))[:5]:
    if u.endswith('.pdf'): continue
    time.sleep(3)
    try:
        t = html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', get(u), flags=re.S))); t = re.sub(r'\s*\n\s*', ' ⏎ ', t)
        i = t.find('Pick Up'); print('=== AQ', u, len(t), '\n', t[600:3600], '\n')
    except Exception as x: print('ERR', u, str(x)[:80])
