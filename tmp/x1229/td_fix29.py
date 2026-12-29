# 12/29 夜：TicketDive の 15:00・19:00 発売の枠に締切を入れる（19:47 に売り場のページで読んだ値）
# 当日券2つは売り場に「いつまで」がない＝公演の終わりの時刻（売り場のページの日程）で締める
import io, os, re, sys, json
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
L = 'tmp/x1112/index.lock'
W = {65682: ('1/5 23:59', '2027-01-05'), 73956: ('1/16 10:15', '2027-01-16'),
     73869: ('12/29 17:00', '2026-12-29'), 73870: ('12/29 21:30', '2026-12-29')}
apply = '--apply' in sys.argv
if apply:
    fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_fix29'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s); D = {e['id']: e for e in E}
    for i, (end, day) in W.items():
        n = 0
        for t in D[i]['tickets']:
            m = re.search(r'12/29 \d+:\d\d発売$', t['type'])
            if not m: continue
            assert 'ticketdive' in t['url'] and t['date'] == day, (i, t)
            t['type'] = t['type'][:m.start()] + '〜' + end; t.pop('startDate', None); n += 1
        assert n == 1, (i, n)
    e = D[73956]   # 売り場の出演の欄は9組＝足りない2組を足す・渋谷DESEO は東京
    assert 'ponderosa' not in e['artist']
    e['artist'] += '／ponderosa may bloom／Drawry.'
    for i in (73956, 73870):   # 73870 は売り場のページに「東京都渋谷区渋谷1-24-7」
        assert D[i]['prefecture'] == ''
        D[i]['prefecture'] = '東京'
        D[i]['tickets'] = [dict(t, type=t['type'].replace('（R9年 1/16', '（東京 R9年 1/16').replace('（12/29 19:00公演', '（東京 12/29 19:00公演')) for t in D[i]['tickets']]
    for i in W: print(json.dumps({k: D[i][k] for k in ('id', 'artist', 'prefecture', 'tickets')}, ensure_ascii=False))
    new = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('check', C.check(s, new, E))
    if apply:
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(new)
        print('書いた', len(E))
finally:
    if apply: os.remove(L)
