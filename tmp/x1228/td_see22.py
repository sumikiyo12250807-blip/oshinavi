# 読むだけ：カードの枠の中身と、売り場のページの文字（券種の並びの所）
import io, os, re, sys, html, time, json, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
a, b, E = C.locate(s)
D = {str(e['id']): e for e in E}
for i in sys.argv[1].split(','):
    e = D[i]; print('■', i, e['name'], e.get('url'))
    us = set()
    for t in e['tickets']:
        print('   ', json.dumps(t, ensure_ascii=False)); us.add(t.get('url') or e.get('url'))
    for u in us:
        if not u or 'ticketdive' not in u: continue
        h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
        h = re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h)))
        k = [m.start() for m in re.finditer('販売|受付|抽選', x)]
        print('  売り場', u, len(x), '|', x[max(0, (k[0] if k else 0) - 200):(k[0] if k else 0) + 1300]); time.sleep(2)
