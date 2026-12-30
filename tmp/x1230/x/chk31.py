# 文に使う所の裏を取る（読むだけ）：プラン9の全公演・2〜3日後の行・載っている記事・アイスリボンの公式・トレンド
import html, io, json, os, re, sys, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
print('## プラン9')
for i in range(68066, 68077): print(i, E[i].get('dateLabel'), '|', [t['type'] for t in E[i]['tickets']])
print('## 1/1・1/2 の行')
for i in (36480, 73787, 73617, 55738, 68535, 73332, 73336, 72954, 7075, 66592, 71819, 73796, 23588, 23593, 61431, 64485, 66568, 70119, 70387, 72450, 73343, 65944, 73432, 73456, 73542, 73233, 71326, 68297, 73841, 69236, 55371, 56508, 71394, 70068, 71386, 71574, 73074, 73086, 72717, 72718, 71781, 71780):
    e = E[i]; print(i, '|', e['artist'][:40], '|', e['name'][:60], '|', e.get('dateLabel'), '|', (e.get('venue') or '')[:40], '|', [t['type'][:90] for t in e['tickets'] if t.get('startDate') in ('2027-01-01', '2027-01-02')][:3])
print('## 記事')
A = json.load(io.open('tools/pickup_articles.json', encoding='utf-8')); A = A if isinstance(A, list) else list(A.values())
P = {p['id'] for p in json.load(io.open('tmp/x1230/x/pick_1231.json', encoding='utf-8'))}
print(len(A), json.dumps(A[0], ensure_ascii=False)[:300], '\n…', json.dumps(A[-1], ensure_ascii=False)[:300])
for a in A:
    s = json.dumps(a, ensure_ascii=False)
    if any(re.search(r'(?<!\d)%d(?!\d)' % i, s) for i in P): print('明日の発売と重なる記事:', s[:300])
def get(u, enc='utf-8'):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode(enc, 'replace')
try:
    t = re.sub(r'\s*\n\s*', ' ⏎ ', html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', get('https://iceribbon.com/', 'cp932'), flags=re.S)))); print('## アイスリボン', t[:1500])
except Exception as x: print('ERR ice', x)
try:
    t = get('https://trends24.in/japan/'); print('## トレンド', re.findall(r'class=trend-link[^>]*>([^<]+)<|class="trend-link"[^>]*>([^<]+)<', t)[:30])
except Exception as x: print('ERR trend', x)
