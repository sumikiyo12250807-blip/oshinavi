# 12/28 夜の便：TicketDive の今夜発売の枠に締切を入れる（枠の「12/28 時刻発売」の所だけを替える＝県・券種・ほかの枠は触らない）
# 使い方 td_fix22.py 1|2 [--apply]   1＝22:00 までに発売した分／2＝22:20・22:30 発売の分（発売のあとに売り場を読み直して合っていること）
import io, os, re, sys, json, collections
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
L = 'tmp/x1112/index.lock'
W1 = {70715: '1/2 20:59', 73440: '1/14 18:00', 71229: '1/30 23:59', 73420: '1/8 23:59', 71210: '1/15 23:59', 70629: '1/11 23:59', 71212: '1/16 23:59',
      71215: '1/16 23:59', 72623: '1/8 23:59', 73490: '2/10 23:59', 67613: '3/7 23:59', 73422: '1/8 23:59', 65673: '12/31 22:35', 69005: '2/27 23:59',
      70659: '1/17 16:35', 70721: '2/10 23:59', 71198: '1/11 19:35', 71214: '1/16 23:59', 73416: '1/8 23:59'}
W2 = {58930: '2/15 23:59', 69323: '2/12 23:59'}
if os.path.exists('tmp/x1228/td_w2.json'): W2 = {int(k): v for k, v in json.load(io.open('tmp/x1228/td_w2.json', encoding='utf-8')).items()}
SOLD = {73490}
W = W1 if sys.argv[1] == '1' else W2
apply = '--apply' in sys.argv
if apply:
    fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_fix22'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s); D = {e['id']: e for e in E}
    st = collections.Counter(('startDate' in t) for e in E for t in e['tickets'] if 'ticketdive' in str(t.get('url')) and '〜' in t['type'] and '発売' not in t['type'])
    so = collections.Counter(repr(t.get('soldout')) for e in E for t in e['tickets'] if 'ticketdive' in str(t.get('url')) and 'soldout' in t)
    print('受付中の TicketDive 枠に startDate がある/ない', dict(st), '売り切れの印の形', dict(so))
    for i, end in W.items():
        n = 0
        for t in D[i]['tickets']:
            m = re.search(r'12/28 \d+:\d\d発売(〜[\d/]+ [\d:]+)?$', t['type'])
            if not m or 'ticketdive' not in str(t.get('url')): continue
            mo, da = map(int, end.split()[0].split('/'))
            assert t['date'] == '%d-%02d-%02d' % (2026 if mo == 12 else 2027, mo, da), (i, t)
            t['type'] = t['type'][:m.start()] + '〜' + end; t.pop('startDate', None); n += 1
            if i in SOLD: t['soldout'] = True
            print(i, t['type'], t['date'], '売切' if t.get('soldout') else '')
        assert n == (2 if i == 70715 else 1), (i, n)
        if i == 58930:   # 券種・締切・売り場のページが同じ枠が2つになる＝1つに
            k = []
            for t in D[i]['tickets']:
                if t not in k: k.append(t)
            assert len(k) == len(D[i]['tickets']) - 1
            D[i]['tickets'] = k; print('  1つにまとめた', [t['type'] for t in k])
        if i in (71214, 71215) and not any('前方エリア' in t['type'] for t in D[i]['tickets']):
            u = D[i]['tickets'][-1]
            u['type'] = u['type'].replace('前売販売（', '前売販売 一般エリア（')
            D[i]['tickets'].append({'type': '前売販売 前方エリア（東京 R9年 1/17公演）〜12/30 23:59', 'date': '2026-12-30', 'url': u['url']})
            print('  足した', D[i]['tickets'][-1]['type'])
    if apply:
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(s[:a] + C.dump(E, True, '\r\n') + s[b:])
        print('書いた', len(E))
finally:
    if apply: os.remove(L)
