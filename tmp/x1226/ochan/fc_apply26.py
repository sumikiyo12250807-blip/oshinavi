# 12/26 夜 ファンクラブ先行：おっちゃんの報告と、別の係が公式ページだけで読み直した fc_read.json が一致した分を足す
#   新しいカード 13枚（1,2,3,4,6,7,8,10,11,12,13,14,15,16 のうち 14件）＋今あるカードへの足し込み 2枚（5＝55653・9＝64242）
#   python fc_apply26.py [--apply]
import io, os, re, sys, json, time, datetime, subprocess
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import compact_events as C
APPLY = '--apply' in sys.argv
R = {x['no']: x for x in json.load(io.open('tmp/x1226/ochan/fc_read.json', encoding='utf-8'))}
TODAY = '2026-12-26'
W = '月火水木金土日'
def md(d):
    y, m, dd = map(int, d.split('-')); return ('R9年 ' if y == 2027 else '') + '%d/%d' % (m, dd)
def jp(d):
    x = datetime.date.fromisoformat(d); return '%d年%d月%d日(%s)' % (x.year, x.month, x.day, W[x.weekday()])
def pf(p): return p if p == '北海道' else re.sub(r'[都府県]$', '', p)
FILL = {'日本武道館': '東京', 'Kanadevia Hall': '東京', 'SGCホール有明': '東京'}
for x in R.values():
    for s in x['shows']: s['venue'] = s['venue'].replace('I’MA SHOW', 'I’M A SHOW')
    for s in x['shows']:
        s['pref'] = pf(s['pref'] or FILL[s['venue']])
def lab(shows):
    shows = sorted(shows, key=lambda s: s['date'])
    p = '・'.join(dict.fromkeys(s['pref'] for s in shows)); a, b = shows[0]['date'], shows[-1]['date']
    return '%s %s公演' % (p, md(a) if a == b else md(a) + '〜' + md(b).replace('R9年 ', ''))
def slot(head, shows, st, en, url):
    e = md(en[:10]) + ' ' + en[11:]
    if st[:10] <= TODAY: when = '〜' + e
    else: when = '%s %s発売 〜%s' % (md(st[:10]), st[11:], e)
    return {'type': '%s（%s）%s' % (head, lab(shows), when), 'date': en[:10], 'startDate': st[:10], 'url': url}
F = 'ファンクラブ先行（会員限定・%s）'
#  番号: (出演者, 公演名, ジャンル, [(窓の番号, 枠の名前)], 対象の公演の絞り)
P = {
 1: ('／'.join(R[1]['artists']), None, 'jpop', [(0, F % 'EXILE・THE JET BOY BANGERZ・We are D.I・抽選'), (3, F % 'EXILE TRIBE 各ファンクラブ・抽選')], None),
 2: ('フレン・E・ルスタリオ／星川サラ／イブラヒム', None, 'vtuber', [(1, F % '総合ファンクラブ・抽選'), (2, 'イープラス先行（抽選）')], None),
 3: ('／'.join(R[3]['artists']), None, 'engeki', [(0, F % '抽選'), (1, 'オフィシャル先行（抽選）')], None),
 4: ('中島健人', '中島健人 "THE KENTY" LIVE TOUR 2027 -SUPER DIAMOND-', 'jpop', [(0, F % 'ファミリークラブ会員・抽選')], lambda s: s['date'] <= '2027-07-25'),
 6: (None, None, 'jpop', [(0, F % 'Hello! Project会員・2次')], None),
 7: ('吉田光里（アンジュルム）／坂本葵花（アンジュルム）', None, 'jpop', [(0, F % 'Hello! Project会員')], None),
 8: (None, None, 'jpop', [(0, F % 'M-line club 2次・Hello! Project NEXT先行')], None),
 10: (None, None, 'jpop', [(0, F % 'M-line club・Hello! Project会員・当日券の予約抽選')], None),
 11: (None, None, 'jpop', [(0, F % 'M-line club 2次・Hello! Project NEXT先行・15:50と18:00の公演')], None),
 12: ('南なつ（CANDY TUNE）', None, 'jpop', [(0, F % '年会費コース会員')], None),
 13: (None, None, 'jpop', [(0, F % 'Hello! Project会員・当日券の予約抽選')], None),
 14: (None, None, 'fanevent', [(0, F % '炭酸は強めで・抽選')], None),
 15: ('原因は自分にある。', '原因は自分にある。 LIVE TOUR 2027 深溟', 'jpop', [(0, F % 'EBiDAN・抽選・同行者は会員でなくても可')], None),
 16: ('DISH//', None, 'jpop', [(0, F % '皿組GOLD会員・アルバム予約購入者・抽選')], None),
}
NEW = []
for no, (art, name, g, wins, flt) in P.items():
    x = R[no]; sh = sorted(x['shows'], key=lambda s: (s['date'], s['start']))
    tgt = [s for s in sh if (flt is None or flt(s))]
    prefs = list(dict.fromkeys(s['pref'] for s in sh)); ven = list(dict.fromkeys(s['venue'] for s in sh))
    a, b = sh[0]['date'], sh[-1]['date']
    dl = jp(a) + ('' if a == b else '〜' + jp(b)) + ' ' + '・'.join(prefs) + (' ' + ven[0] if len(ven) == 1 else '')
    NEW.append({'artist': art or '／'.join(x['artists']), 'name': name or x['title'], 'date': b, 'dateLabel': dl,
        'venue': ven[0] if len(ven) == 1 else '全国ツアー（%s）' % '／'.join(ven), 'prefecture': '・'.join(prefs),
        'genre': g, '_genre': g, '_extraGenres': [], 'price': None,
        'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': x['url']},
        'tickets': [slot(h, tgt, x['windows'][i]['start'], x['windows'][i]['end'], x['url']) for i, h in wins],
        'verified': True, 'verifiedAt': TODAY, '_srcgenre': 'official:', '_genreBy': 'FC先行＝出演者で決めた（memory project_fc_presale_public ①）'})
K = R[5]; KS = []
for w in K['windows']:
    if '(FC)' in (w['who'] or '') and w['end'][:10] > TODAY:
        s = [s for s in K['shows'] if s['pref'] == w['target'][:len(s['pref'])]]
        assert len(s) == 1, w
        t = slot(F % 'SPチケット・抽選・当選確約', s, w['start'] + ' 00:00', w['end'], K['url']); KS.append(t)
M = R[9]; MS = [slot(F % 'M-line club会員', M['shows'], M['windows'][0]['start'], M['windows'][0]['end'], M['url'])]
for n in NEW:
    print('●', n['genre'], '｜', n['artist'], '｜', n['name'], '｜', n['dateLabel'], '｜', n['venue'])
    for t in n['tickets']: print('    ', t['type'], '｜', t['startDate'], '→', t['date'])
for t in KS + MS: print('＋', t['type'], '｜', t['startDate'], '→', t['date'])
if not APPLY: sys.exit()
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fc_apply26'); os.close(fd); break
    except FileExistsError: time.sleep(10)
ids = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text); nid = max(e['id'] for e in E)
    have = {(e.get('links') or {}).get('official') for e in E}
    for n in NEW:
        if n['links']['official'] in have: print('もうある', n['name']); continue
        nid += 1; ids.append(nid); E.append({'id': nid, **n})
    for e in E:
        if e['id'] == 55653 and not any('ファンクラブ先行' in t['type'] for t in e['tickets']):
            e['tickets'] += KS; e['date'] = '2027-08-30'
            e['dateLabel'] = '2026年12月20日(日)〜2027年8月30日(月)'
            e['venue'] += '／Zepp DiverCity(TOKYO)'; e['prefecture'] = '愛知・大阪・福岡・北海道・岐阜・沖縄・宮城・東京'
            e['links']['official'] = K['url']; e['verifiedAt'] = TODAY; e.pop('_review', None)
        if e['id'] == 64242 and not any('ファンクラブ先行' in t['type'] for t in e['tickets']):
            e['tickets'] += MS; e['links']['official'] = M['url']; e['verifiedAt'] = TODAY
            e['name'] = M['title']
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('足した id', ids)
lg = ['', '## 12/26 夜 ファンクラブ先行（おっちゃんの報告＋別の係が公式ページで読み直して一致）%d件＋足し込み 55653・64242' % len(ids)]
lg += ['- id=%d %s → %s ／ %s' % (i, n['name'], n['genre'], n['links']['official']) for i, n in zip(ids, NEW)]
io.open('logs/assigned_2026-12-26.md', 'a', encoding='utf-8').write('\n'.join(lg) + '\n')
