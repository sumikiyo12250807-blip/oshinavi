# 同じ受付が「時刻つき2枠以上」と「時刻なし1枠」で重なっているカードを探す（--apply で 62043 だけ直す）
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); n = 0
R = re.compile(r'【\d{1,2}月\d{1,2}日（.）\d{1,2}:\d{2}公演】')
out = {}
for e in E:
    ts = e.get('tickets') or []; pia = (e.get('links') or {}).get('pia') or ''
    u = lambda t: t.get('url') or pia
    timed = [(R.sub('', t['type']), t['date'], u(t)) for t in ts if R.search(t['type'])]
    for i, t in enumerate(ts):
        k = (t['type'], t['date'], u(t))
        if not R.search(t['type']) and timed.count(k) >= 2: out.setdefault(e['id'], []).append(i); print(e['id'], e['name'][:30], '|', t['type'], '| 時刻つき', timed.count(k), '| 印', bool(t.get('soldout')))
print('カード', len(out))
if '--apply' in sys.argv:
    LK = 'tmp/x1112/index.lock'
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'dup_time'); os.close(fd); break
        except FileExistsError: time.sleep(5)
    try:
        h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
        e = next(x for x in E if x['id'] == 62043); assert out[62043] == [8] and len(e['tickets']) == 9
        del e['tickets'][8]
        s, end, _ = C.locate(h); h = h[:s] + C.dump(E, True, '\r\n') + h[end:]; assert '\r\r\n' not in h
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h); print('62043 直した', len(e['tickets']))
    finally: os.remove(LK)
