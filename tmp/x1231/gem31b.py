# 公式のお知らせと、いまのカード・似た形（これから始まる先行・一般）の見本を読む（読むだけ）
import html, io, json, os, re, sys, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
EV = C.load(io.open('index.html', encoding='utf-8', newline='').read())
print(json.dumps([e for e in EV if e['id'] == 74056][0], ensure_ascii=False, indent=1))
n = 0
for e in EV:
    for t in e['tickets']:
        if re.search(r'(先行|抽選).*1/9 \d+:\d\d発売〜', t.get('type') or '') and 'pia.jp' in (t.get('url') or e.get('url') or '') + json.dumps(e.get('links') or '') and n < 3: n += 1; print(e['id'], json.dumps(t, ensure_ascii=False))
h = urllib.request.urlopen(urllib.request.Request('https://hololive.hololivepro.com/news/20261228-01-430/', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h))))
i = t.find('トークショー'); print(t[i:i + 4500]); print(set(re.findall(r'https?://[^"\']*pia[^"\']*', h)))
