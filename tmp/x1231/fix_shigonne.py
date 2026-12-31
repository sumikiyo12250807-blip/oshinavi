# シゴンヌ：売り場から消えた一般発売（76444・開くと500）→ いま売っている 機材開放指定席（当日引換券）80918（12/31 13:40 に売り場で見た：1/3＝予定数終了・1/4 の2回＝販売中 〜1/3 23:59）／45301 は一般が販売中〜1/23
import io, os, re, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(180):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_shigonne'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    for i, p, ed, d, so in ((41817, 56945, '1/2', '2027-01-02', True), (41818, 56947, '1/3', '2027-01-03', False), (41819, 56948, '1/3', '2027-01-03', False)):
        e = by[i]; k = [t for t in e['tickets'] if '/76444/' in (t.get('url') or '')]; assert len(k) == 1
        t = k[0]; m = re.search(r'（東京 R9年 [^）]*公演）', t['type']).group(0)
        t['type'] = '機材開放指定席（当日引換券）先着販売' + m + '〜R9年 ' + ed + ' 23:59'; t['date'] = d; t['url'] = 'https://ticket.fany.lol/reception/80918/%d' % p; t.pop('startDate', None)
        if so: t['soldout'] = True; t['soldoutSince'] = '2026-12-31'
        print(i, t)
    t = next(t for t in by[45301]['tickets'] if '/73323/' in t['url'])
    t['type'] = t['type'].replace('11/15 10:00発売〜', '〜'); t.pop('startDate', None); print(45301, t)
    a, b, _ = C.locate(s); out = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
