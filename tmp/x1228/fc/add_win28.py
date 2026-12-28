# -*- coding: utf-8 -*-
# 12/28 見回り：match28.py のあとに回す。
#  ① カードがもうある組に、読み直しと一致したファンクラブ受付の枠を足す（鍵の中）
#  ② 残り（カードなし）を G.json に・verify_G.json は読み直しの写し（official が同じ別公演は URL に #… を付ける）
import io, os, sys, json, time, datetime
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1228/fc/'
ok = json.load(io.open(D + 'ok_F.json', encoding='utf-8'))
HAVE = {('BIGMAMA', '2027-04-02'): 61493, ('BIGMAMA', '2027-03-19'): 61494, ('ASKA', '2027-05-22'): 68918, ('BREAKERZ', '2027-07-25'): 69194, ('ファントムシータ', '2027-02-14'): 62015, ('純烈', '2027-03-20'): 70363, ('岡村和義', '2027-05-21'): 71353}
TAG = {('BREAKERZ', '2027-04-30'): '#zepphaneda', ('アルルカン', '2027-04-03'): '#april', ('アルルカン', '2027-04-29'): '#final'}
R = lambda d: ('R9年 ' if d[:4] == '2027' else '') + '%d/%d' % (int(d[5:7]), int(d[8:10]))
key = lambda t: (t['artist'], min(s['date'] for s in t['shows']))
G = []; W = []; seen = set()
for t in ok:
    k = (t['url'], min(s['date'] for s in t['shows']), t['windows'][0]['end'])
    if k in seen: print('重なり＝外す', t['artist'], t['name']); continue
    seen.add(k)
    if key(t) in HAVE: W.append((HAVE[key(t)], t))
    else:
        t['url'] += TAG.get(key(t), ''); G.append(t)
json.dump(G, io.open(D + 'G.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(json.load(io.open(D + 'verify_F.json', encoding='utf-8')), io.open(D + 'verify_G.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('新しいカード', len(G), [key(t) for t in G], '／枠を足す', [(i, t['artist']) for i, t in W])
if '--apply' not in sys.argv: sys.exit()
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_win28'); os.close(fd); break
    except FileExistsError: time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); by = {e['id']: e for e in E}
    for i, t in W:
        e = by[i]; ds = sorted(x['date'] for x in t['shows'])
        if i == 71353:   # 千葉・神奈川だけのカード → 全国20公演のツアーのカードに広げる（一般の枠はそのまま）
            sh = sorted(t['shows'], key=lambda x: x['date']); wd = '月火水木金土日'
            jp = lambda d: '%d年%d月%d日(%s)' % (int(d[:4]), int(d[5:7]), int(d[8:10]), wd[datetime.date.fromisoformat(d).weekday()])
            for x in e['tickets']: x.setdefault('url', e['links']['pia'])
            e['name'] = t['name']; e['date'] = ds[-1]; e['dateLabel'] = jp(ds[0]) + '〜' + jp(ds[-1]) + ' 全国ツアー'
            e['venue'] = '全国ツアー（%s）' % '／'.join(dict.fromkeys(x['venue'] for x in sh)); e['prefecture'] = '・'.join(dict.fromkeys(x['pref'] for x in sh))
        assert e['date'] == ds[-1], (i, e['date'], ds)
        rng = R(ds[0]) + ('' if ds[0] == ds[-1] else '〜' + R(ds[-1]).replace('R9年 ', ''))
        for w in t['windows']:
            st, en = w['start'], w['end']
            when = ('' if st[:10] <= time.strftime('%Y-%m-%d') else '%s %s発売 ' % (R(st), st[11:])) + '〜%s %s' % (R(en), en[11:])
            lab = 'ファンクラブ先行（会員限定・%s）（%s %s公演）%s' % (w['fc'], e['prefecture'], rng, when)
            if any(x['type'] == lab for x in e['tickets']): print('もうある', i, lab); continue
            for x in e['tickets']:
                if not x.get('url') and e['links'].get('pia'): x['url'] = e['links']['pia']
            e['tickets'].append({'type': lab, 'date': en[:10], 'startDate': st[:10], 'url': t['url']}); print('足した', i, lab)
        e['links']['official'] = e['links'].get('official') or t['url']
    new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
