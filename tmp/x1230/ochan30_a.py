# おっちゃん 12/30 の優先3件＋今日 10:00 発売の FANY 4枚を売り場で確かめる（読むだけ）・売り切れの書き方の見本も出す
import html, io, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
U = ['79749/63269', '78804/62447', '79026/62729', '80186/63603', '80246/63608']
for u in U:
    for e in E:
        for t in e['tickets']:
            if u in (t.get('url') or ''): print(e['id'], e['artist'][:30], '|', e['name'][:40], '|', {k: v for k, v in t.items()})
    s = urllib.request.urlopen(urllib.request.Request('https://ticket.fany.lol/reception/' + u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
    t = re.sub(r'\s*\n\s*', ' ⏎ ', html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S))))
    i = t.rfind('公演 ⏎ 20'); print('売り場', u, t[i:i + 260], '\n'); time.sleep(3)
n = 0
for e in E:
    for t in e['tickets']:
        if t.get('soldout') and 'fany' in (t.get('url') or '') and n < 2: print('見本', e['id'], t); n += 1
print(os.path.exists('tmp/x1112/index.lock'), time.strftime('%H:%M'))
