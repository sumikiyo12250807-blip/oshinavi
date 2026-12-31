# 書き手が見つけた食い違いを公式で読み直す（読むだけ・カードの中身も出す）
import html, io, json, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
EV = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for i in (67962, 67233, 48599, 51501, 67037, 49863, 69714, 73008):
    e = [x for x in EV if x['id'] == i]; print(json.dumps(e[0], ensure_ascii=False) if e else ('ない', i))
def rd(u):
    h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
    return re.sub(r'[ \t\r\n\u3000]+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)))), h
MAIL = re.compile(r'[\w.+-]+@[\w.-]+')
for u, ws, n in (('https://www.marv.jp/special/jg-stage/ticket.html', ('一般',), 700), ('https://www.kyoto-gekijo.com/performance/2027-jokergame/', ('一般', '発売'), 500), ('https://www.marv.jp/special/jg-stage/anniversary.html', ('一般', '開演', '料金'), 400),
                 ('https://kebabsband.com/live/93558/', ('発売', '開演'), 400), ('https://kebabsband.com/live/93561/', ('発売', '開演'), 400), ('https://shakalabbits.com/news/detail/92613', ('2/14', 'GRAVITY'), 3500)):
    try: t, h = rd(u)
    except Exception as e: print('▶', u, '読めない', e); continue
    print('▶', u, len(t)); last = -9999
    for w in ws:
        for m in re.finditer(w, t):
            if m.start() - last > n: last = m.start(); print('   …', MAIL.sub('[メール]', t[max(0, last - 150):last + n]))
    print('   先:', sorted(set(x for x in re.findall(r'href="(https?://[^"]+)"', h) if re.search(r'pia|eplus|l-tike|ticket', x)))[:12])
    time.sleep(3)
