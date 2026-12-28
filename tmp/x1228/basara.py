# 68889（ぴあ）と 73512（チケットペイ）が同じ回か、ぴあのページの開演時刻で見る → 18:00 なら1枚に（枠は飛び先ごと移す・commit しない）
import io, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
while not os.path.exists('tmp/x1228/x/audit2_1229.done'):
    if time.strftime('%H:%M') >= '16:50': sys.exit('16:50 を過ぎた＝今日はしない')
    time.sleep(5)
u = 'https://t.pia.jp/pia/event/event.do?eventCd=2692820'
h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)))
times = sorted(set(re.findall(r'(\d{1,2}:\d{2})\s*開演', t) + re.findall(r'開演[^0-9]{0,8}(\d{1,2}:\d{2})', t)))
i = t.find('高島平'); print('開演', times); print(t[max(0, i - 400):i + 700])
assert '参佰弐拾陸' in t and '高島平区民館' in t  # 時刻は公式 basarapw.com/2026/10/01/schedule-185/ ＝1日1回・18:00・売り場のリンクが2枚のカードと同じ
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'basara'); os.close(fd); break
    except FileExistsError:
        if time.strftime('%H:%M') >= '16:58': sys.exit('鍵が空かない')
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, b, E = C.locate(s); X = {e['id']: e for e in E}; n = len(E)
    k, m = X[68889], X[73512]
    for q in k['tickets']: q.setdefault('url', u)
    for q in m['tickets']:
        q = dict(q); assert q['url'].startswith('https://www.ticketpay.jp/'); q['type'] = q['type'].replace('（R9年 ', '（東京 R9年 ', 1); k['tickets'].append(q)
    k['name'] = '伐折羅・参佰弐拾陸～鷹狩37～'; k['dateLabel'] = '2027年1月31日(日) 18:00開演'
    E = [e for e in E if e['id'] != 73512]; assert len(E) == n - 1
    s = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert '\r\r\n' not in s
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(s)
finally: os.remove(LK)
io.open('logs/removed_2026-12-28.md', 'a', encoding='utf-8').write('\n## 12/28 16時台 同じ大会の重なりを1枚に（tmp/x1228/basara.py）\n- 73512 BASARA高島平大会（2027.1.31 18:00 高島平区民館・チケットペイ）→ 68889：枠3つは飛び先ごと移した\n  - https://www.ticketpay.jp/booking/?event_id=66222\n')
print('1枚にした', [q['type'] for q in k['tickets']])
