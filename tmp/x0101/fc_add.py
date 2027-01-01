# 1/1 おっちゃんのファンクラブ先行7件（公式の告知に期間がある分・別の係の読み直しと一致したもの）を載せる。見るだけ／--apply
import io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
src = io.open('tmp/x1231/fc/inject_fc.py', encoding='utf-8').read(); i = src.index("W = '月火水木金土日'"); j = src.index('data = json.load('); import datetime; exec(src[i:j])      # md・jp・tm・build を借りる
T = ('東京',); S = lambda d, p, v: {'date': d, 'pref': p, 'venue': v}
FT = [S('2027-01-20', '東京', 'TACHIKAWA STAGE GARDEN'), S('2027-01-21', '東京', 'TACHIKAWA STAGE GARDEN')]
DK = [S('2027-01-24', '東京', 'タワーホール船堀 小ホール'), S('2027-01-30', '東京', 'CITY HALL & GALLERY GOTANDA'), S('2027-01-31', '東京', 'LIQUIDROOM')]
ZA = [S('2027-02-06', '宮城', '仙台電力ホール'), S('2027-02-06', '愛知', 'Niterra日本特殊陶業市民会館 ビレッジホール'), S('2027-02-06', '大阪', '東京建物 Brillia HALL 箕面 大ホール'), S('2027-02-10', '北海道', '札幌市教育文化会館 大ホール'), S('2027-02-10', '福岡', '福岡国際会議場 メインホール'), S('2027-02-10', '東京', 'LINE CUBE SHIBUYA')]
MT = [S('2027-03-%02d' % d, '東京', 'スタァライト劇場') for d in range(9, 16)]
FA = [S('2027-05-22', '埼玉', 'GMOアリーナさいたま（さいたまスーパーアリーナ）'), S('2027-05-23', '埼玉', 'GMOアリーナさいたま（さいたまスーパーアリーナ）')]
ZL = '宮城・愛知・大阪・北海道・福岡・東京 R9年 2/6〜2/10公演'
D = [  # (札, fc の形, ほかの受付[(名前, 公演の文, 開始, 締切)])
 ('kpop', dict(artist='FTISLAND', name='2027 FTISLAND CONCERT ‘FTSODE’ IN JAPAN', shows=FT, url='https://fc.ftisland-official.jp/news/detail/665', windows=[dict(fc='Primadonna Japan 2次・抽選', start='2026-12-30 18:00', end='2027-01-03 23:59')]), []),
 ('kpop', dict(artist='DKB', name='2027 DKB Special Live Tour in Tokyo -Forever- ファンコンサート', shows=DK, url='https://dkb.jp/blogs/infomation/135', windows=[dict(fc='有料FC会員・抽選', start='2026-12-29 18:00', end='2027-01-03 23:59')]),
  [('Danmee ON 先着販売', '東京 R9年 %s公演' % a, '2027-01-12 12:00', e) for a, e in (('1/24', '2027-01-21 23:59'), ('1/30', '2027-01-27 23:59'), ('1/31', '2027-01-28 23:59'))]),
 ('jpop', dict(artist='ZARD', name='フィルムコンサート ZARD Screen Harmony 2027 ~35th Anniversary Finale~', shows=ZA, url='https://wezard.net/35th/screen-harmony/', windows=[dict(fc='Mobile FC WEZARD 有料会員・先着', start='2026-12-23 17:00', end='2027-01-05 23:59')]),
  [('メルマガ会員先行（先着・1/5 23:59までに登録した人）', ZL, '2027-01-08 17:00', '2027-01-11 23:59'), ('一般発売（先着）', ZL, '2027-01-12 18:00', None)]),
 ('enka', dict(artist='華MEN組', name='華MEN組〈第24回〉定期コンサート 華コン', shows=[S('2027-01-24', '東京', '浅草花劇場')], url='https://kamengumi.com/20270124-3/', windows=[dict(fc='FC2次・先着', start='2027-01-04 21:00', end='2027-01-11 21:00')]), [('一般販売（先着）', '東京 R9年 1/24公演', '2027-01-11 21:00', None)]),
 ('enka', dict(artist='華MEN組', name='華MEN組 新年会！〜マダマダここから！2027年も一緒に盛り上がろう Specialファンミーティング〜', shows=[S('2027-01-30', '東京', 'グレースバリ銀座グランデ')], url='https://kamengumi.com/20270124-3/#fm', windows=[dict(fc='FC2次・先着', start='2027-01-05 21:00', end='2027-01-12 21:00')]), [('一般販売（先着）', '東京 R9年 1/30公演', '2027-01-12 21:00', None)]),
 ('engeki', dict(artist='京山陽春／櫻井圭登／松田昇大／田中朝陽／吉田拓也／白又敦／大林素子／斉藤レイ／宮本大誠／三浦浩一', name='舞台「また、会おう」─風がつなぐ僕らの襷─', shows=MT, url='https://stage-mataao.jp/', windows=[dict(fc='出演者のファンクラブ・抽選・SS席とS席', start='2027-01-05 13:00', end='2027-01-11 23:59')]),
  [('オフィシャルキャスト別先行（抽選・SS席とS席）', '東京 R9年 3/9〜3/15公演', '2027-01-05 13:00', '2027-01-11 23:59'), ('プレイガイド先行（抽選）', '東京 R9年 3/9〜3/15公演', '2027-01-18 13:00', '2027-01-24 23:59'), ('一般販売', '東京 R9年 3/9〜3/15公演', '2027-02-23 15:00', None)]),
 ('jpop', dict(artist='FANTASTICS', name='FANTASTICS SPECIAL LIVE 2027 "DAYDREAM"', shows=FA, url='https://m.tribe-m.jp/news/detail?group_id=19&news_id=56377', windows=[dict(fc='FANTASTICS FC・抽選', start='2027-01-09 15:00', end='2027-01-17 23:00'), dict(fc='EXILE TRIBE FC・抽選', start='2027-01-20 15:00', end='2027-01-24 23:00')]),
  [('ローソンチケット先行', '埼玉 R9年 5/22〜5/23公演', '2027-01-27 15:00', '2027-01-31 23:00'), ('ticketbook先行', '埼玉 R9年 5/22〜5/23公演', '2027-01-27 15:00', '2027-01-31 23:00'), ('一般先行', '埼玉 R9年 5/22〜5/23公演', '2027-02-11', None), ('一般発売', '埼玉 R9年 5/22〜5/23公演', '2027-04-17', None)])]
N = []
for g, t, ex in D:
    n = build(t); n['genre'] = g; n['venue'] = n['venue'] if '・' in n['prefecture'] else '／'.join(dict.fromkeys(x['venue'] for x in t['shows'])); n['isNew'] = True if False else None; n.pop('isNew')
    for nm, show, s, e in ex:
        w = '%s発売' % (tm(s) if ' ' in s else md(s)) + (' 〜' + tm(e) if e else '')
        n['tickets'].append({'type': '%s（%s）%s' % (nm, show, w), 'date': (e or s)[:10], 'startDate': s[:10], 'url': t['url']})
    N.append(n)
    print('●', g, n['artist'][:40], '｜', n['name'], '｜', n['dateLabel'], '｜', n['venue'], '｜', n['prefecture']); [print('    ', k['type'], k['date'], k['startDate']) for k in n['tickets']]
if '--apply' in sys.argv:
    LK = 'tmp/x1112/index.lock'
    for _ in range(100):
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fc_add'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が取れない')
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); nid = max(e['id'] for e in E); ids = []
        for n in N:
            assert not any(n['_fcSource'] == (e.get('links') or {}).get('official') for e in E), n['name']
            nid += 1; ids.append(nid); E.append({'id': nid, **n})
        a, b, _ = C.locate(s); out = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert C.load(out) == E and '\r\r\n' not in out
        io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html'); print('足した', ids)
        io.open('logs/assigned_2027-01-01.md', 'a', encoding='utf-8').write('\n## ファンクラブ先行（おっちゃんの知らせ・公式の告知で確かめた）\n' + ''.join('- id=%d %s → %s\n' % (i, n['name'], n['genre']) for i, n in zip(ids, N)))
    finally: os.remove(LK)
