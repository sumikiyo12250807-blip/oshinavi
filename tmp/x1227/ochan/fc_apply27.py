# -*- coding: utf-8 -*-
# 12/27 昼 ファンクラブ先行：おっちゃんの報告と、別の係が公式ページだけで読み直した fc_read.md が一致した分
#   新しいカード 8枚＋72892 FREQ.2027 への足し込み。TAGRIGHT の先行は公式の本文が読めなかったので入れない
#   python fc_apply27.py [--apply]
import io, os, re, sys, time, datetime
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
APPLY = '--apply' in sys.argv
TODAY = '2026-12-27'
W = '月火水木金土日'
ERA = {2026: '', 2027: 'R9年 ', 2028: 'R10年 '}
def md(d):
    y, m, dd = map(int, d.split('-')); return ERA[y] + '%d/%d' % (m, dd)
def jp(d):
    x = datetime.date.fromisoformat(d); return '%d年%d月%d日(%s)' % (x.year, x.month, x.day, W[x.weekday()])
def slot(head, shows, st, en, url):
    a, b = shows[0][0], shows[-1][0]; p = '・'.join(dict.fromkeys(s[1] for s in shows))
    span = md(a) if a == b else md(a) + '〜' + (md(b) if a[:4] != b[:4] else md(b).replace(ERA[int(b[:4])], ''))
    e = md(en[:10]) + ' ' + en[11:]
    when = '〜' + e if st[:10] <= TODAY else '%s %s発売 〜%s' % (md(st[:10]), st[11:], e)
    return {'type': '%s（%s %s公演）%s' % (head, p, span, when), 'date': en[:10], 'startDate': st[:10], 'url': url}
F = 'ファンクラブ先行（会員限定・%s）'
CT, FZ, EB = 'https://candytune.asobisystem.com/news/detail/', 'https://fruitszipper.asobisystem.com/news/detail/', 'https://ebidan.jp/news/detail/'
# (出演者, 公演名, [(日, 県, 会場)], [(枠の名前, 始まり, 終わり, URL)])
P = [
 ('CANDY TUNE', 'CANDY TUNE 桐原美月 生誕祭 2027', [('2027-03-24', '東京', 'SGCホール有明')],
  [(F % '年会費コース会員', '2026-12-24 18:00', '2027-01-07 23:59', CT + '100219')]),
 ('櫻井優衣（FRUITS ZIPPER）', 'FRUITS ZIPPER 櫻井優衣 生誕祭 2027', [('2027-03-03', '東京', 'SGCホール有明')],
  [(F % '年会費コース会員', '2026-12-24 18:00', '2027-01-07 23:59', FZ + '99569')]),
 ('CANDY TUNE', 'CANDY TUNE 4th ANNIVERSARY LIVE 2027', [('2027-06-26', '埼玉', 'GMOアリーナさいたま'), ('2027-06-27', '埼玉', 'GMOアリーナさいたま')],
  [(F % 'CANDY TUNE 有料会員・抽選', '2026-12-26 18:00', '2027-01-07 23:59', CT + '100379'),
   (F % 'KAWAII LAB. 有料会員・抽選', '2026-12-26 18:00', '2027-01-14 23:59', 'https://fanpla.jp/fanplus_news/detail/2794')]),
 ('ICEx', 'ICEx 4th Anniversary Concert 2027 "FUN FUN COOLer"', [('2027-03-31', '東京', 'Kanadevia Hall')],
  [(F % 'ICEx COOLer BOX会員・2次・抽選・同行者は会員でなくても可', '2026-12-26 19:00', '2027-01-07 23:59', EB + '21142761')]),
 ('iiONDO', 'iiONDO 2nd Fan Meeting', [('2027-04-24', '神奈川', 'KT Zepp Yokohama')],
  [(F % 'ひだまりん家会員・2次・抽選・同行者は会員でなくても可', '2026-12-26 10:30', '2027-01-11 23:59', EB + '11000374')]),
 ('Lienel', 'Lienel 7th Live Tour 2027「TOKI×MEKI=SERENADE」',
  [('2027-04-03', '愛知', 'Niterra日本特殊陶業市民会館 フォレストホール'), ('2027-04-04', '愛知', 'Niterra日本特殊陶業市民会館 フォレストホール'),
   ('2027-05-04', '大阪', '大阪国際会議場 メインホール（グランキューブ大阪）'), ('2027-05-05', '大阪', '大阪国際会議場 メインホール（グランキューブ大阪）'),
   ('2027-05-07', '福岡', '福岡サンパレス'), ('2027-05-16', '東京', '東京国際フォーラム ホールA')],
  [(F % 'EBiDAN・抽選・同行者は会員でなくても可', '2026-12-25 15:00', '2027-01-11 23:59', EB + '50002029')]),
 ('M!LK', 'M!LK 1st DOME TOUR「僕たちはM!LKです！」',
  [('2027-10-23', '東京', '東京ドーム'), ('2027-10-24', '東京', '東京ドーム'), ('2028-01-22', '愛知', 'バンテリンドーム ナゴヤ'), ('2028-01-23', '愛知', 'バンテリンドーム ナゴヤ'),
   ('2028-01-29', '福岡', 'みずほPayPayドーム福岡'), ('2028-01-30', '福岡', 'みずほPayPayドーム福岡'), ('2028-02-11', '大阪', '京セラドーム大阪'),
   ('2028-02-12', '大阪', '京セラドーム大阪'), ('2028-02-13', '大阪', '京セラドーム大阪'), ('2028-03-04', '北海道', '大和ハウス プレミストドーム'), ('2028-03-05', '北海道', '大和ハウス プレミストドーム')],
  [(F % 'PREMIUM MILK会員・抽選', '2026-12-26 20:00', '2027-01-15 5:00', EB + '21142873')]),
 ('FRUITS ZIPPER', 'FRUITS ZIPPER 5th ANNIVERSARY LIVE 2027',
  [('2027-06-12', '兵庫', 'ノエビアスタジアム神戸'), ('2027-06-13', '兵庫', 'ノエビアスタジアム神戸'), ('2027-07-10', '東京', 'MUFG スタジアム（国立競技場）'), ('2027-07-11', '東京', 'MUFG スタジアム（国立競技場）')],
  [(F % '年会費コース会員', '2026-12-25 12:00', '2027-02-01 23:59', FZ + '100377')]),
]
SH = [('2027-01-31', '愛知', 'COMTEC PORTBASE')]
FREQ = [slot(F % '安達祐人 Digital Membership・抽選', SH, '2026-12-26 12:00', '2027-01-04 23:59', 'https://weverse.io/yutoadachi/notice/42108'),
        slot(F % 'WILD BLUE・抽選', SH, '2026-12-26 12:00', '2027-01-04 23:59', 'https://wildblue-official.com/news/freq2027/'),
        slot('プレリザーブ', SH, '2027-01-07 18:00', '2027-01-11 23:59', 'https://t.pia.jp/pia/event/event.do?eventCd=2690389')]
text = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(text)
print('前からのカードのジャンル')
for e in E:
    if re.search(r'CANDY TUNE|FRUITS ZIPPER|櫻井優衣|ICEx|iiONDO|Lienel|M!LK|原因は自分にある|EBiDAN', e['artist'] + e['name']):
        print('  ', e['id'], e['genre'], '｜', e['artist'][:30], '｜', e['name'][:50], '｜', e['dateLabel'][:40])
NEW = []
for art, name, sh, wins in P:
    prefs = list(dict.fromkeys(s[1] for s in sh)); ven = list(dict.fromkeys(s[2] for s in sh)); a, b = sh[0][0], sh[-1][0]
    NEW.append({'artist': art, 'name': name, 'date': b,
        'dateLabel': jp(a) + ('' if a == b else '〜' + jp(b)) + ' ' + '・'.join(prefs) + (' ' + ven[0] if len(ven) == 1 else ''),
        'venue': ven[0] if len(ven) == 1 else '全国ツアー（%s）' % '／'.join(ven), 'prefecture': '・'.join(prefs),
        'genre': 'jpop', '_genre': 'jpop', '_extraGenres': [], 'price': None,
        'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': wins[0][3]},
        'tickets': [slot(h, sh, st, en, u) for h, st, en, u in wins],
        'verified': True, 'verifiedAt': TODAY, '_srcgenre': 'official:', '_genreBy': 'FC先行＝出演者で決めた（memory project_fc_presale_public ①）'})
for n in NEW:
    print('●', n['artist'], '｜', n['name'], '｜', n['dateLabel'], '｜', n['venue'])
    for t in n['tickets']: print('    ', t['type'], '｜', t['startDate'], '→', t['date'])
for t in FREQ: print('＋72892', t['type'], '｜', t['startDate'], '→', t['date'])
if not APPLY: sys.exit()
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fc_apply27'); os.close(fd); break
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
        if e['id'] == 72892 and not any('ファンクラブ先行' in t['type'] for t in e['tickets']):
            e['tickets'] = FREQ + e['tickets']; e['verifiedAt'] = TODAY
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('足した id', ids)
if ids:
    lg = ['', '## 12/27 昼 ファンクラブ先行（おっちゃんの報告＋別の係が公式ページで読み直して一致）%d件＋足し込み 72892' % len(ids)]
    lg += ['- id=%d %s → %s ／ %s' % (i, n['name'], n['genre'], n['links']['official']) for i, n in zip(ids, NEW)]
    io.open('logs/assigned_2026-12-27.md', 'a', encoding='utf-8').write('\n'.join(lg) + '\n')
