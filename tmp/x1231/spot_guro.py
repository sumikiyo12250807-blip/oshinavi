# 森ノ宮お正月SP 3回の出演者を売り場どおりに（登録の名前を全部含む時だけ）
import html, io, os, re, sys, time, urllib.request
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
h = urllib.request.urlopen(urllib.request.Request('https://ticket.fany.lol/event/detail/23574', headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
t = re.sub(r'\n\s*\n+', '\n', html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'(?s)<(script|style).*?</\1>', '', h))))
P = {a: b.strip() for a, b in re.findall(r'2027/01/01\(金・祝\)[^\n]*開演 (\d+:\d\d)\s*\n会場名\n[^\n]*\n出演者\n([^\n]+)', t)}
print(P)
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_guro'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    for i, k in ((61234, '11:00'), (61235, '13:30'), (61236, '16:00')):
        o, n = by[i]['artist'].split('／'), P[k].split('／')
        if set(o) < set(n): by[i]['artist'] = P[k]; print(i, '足した', set(n) - set(o))
        else: print(i, 'そのまま・登録だけ', set(o) - set(n), '売り場だけ', set(n) - set(o))
    a, b, _ = C.locate(s); out = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
