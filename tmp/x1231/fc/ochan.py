# 12/31 11:27 おっちゃんの報告（ファンクラブ先行8件・D'ESPAIRSRAY はもう 74502 にある）→ O.json（係の結果と同じ形）と、もうあるカードの一覧
import io, json, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools'); import compact_events as C
D = 'C:/Users/user/oshinavi/tmp/x1231/fc/'
S = lambda *a: [dict(date='2027-' + d, venue=v, pref=p) for d, v, p in a]
W = lambda fc, s, e: dict(fc=fc, start=s, end=e)
O = [
 dict(artist='チェ・ジニョク', name='HAPPY JIN HYUK DAY', url='https://fc.jinhyukchoi.jp/news/20261212/', shows=S(('02-11', '一ツ橋ホール', '東京')), windows=[W('FC2次抽選', '2026-12-30 18:00', '2027-01-05 23:59')]),
 dict(artist='FEST VAINQUEUR', name='FEST VAINQUEUR SPRING TOUR『DAYBREAK』', url='https://fest-fc.fanpla.jp/news/detail/101015', shows=S(('02-27', '仙台spaceZero', '宮城'), ('02-28', '仙台spaceZero', '宮城'), ('03-06', 'Yogibo HOLY MOUNTAIN', '大阪'), ('03-07', 'Yogibo HOLY MOUNTAIN', '大阪'), ('03-12', 'livehouse IMAGE', '岡山'), ('03-13', 'livehouse IMAGE', '岡山'), ('04-03', 'Music Lab.濱書房', '神奈川'), ('04-04', 'Music Lab.濱書房', '神奈川'), ('04-10', '池袋EDGE', '東京'), ('04-11', '池袋EDGE', '東京'), ('04-24', '札幌Crazy Monkey', '北海道'), ('04-25', '札幌Crazy Monkey', '北海道')), windows=[W('LIONHEART会員最速抽選', '2026-12-30 21:00', '2027-01-11 23:59')]),
 dict(artist='NICOLE', name='NICOLE FANMEETING 2027 – Dear my Statice', url='https://nicole-official.jp/infomation/202612/1426/', shows=S(('03-13', '明治安田ホール丸の内', '東京')), windows=[W('FC1次', '2026-12-28 18:00', '2027-01-11 23:59'), W('FC2次', '2027-01-14 18:00', '2027-01-24 23:59')]),
 dict(artist='T-SQUARE', name='T-SQUARE CONCERT TOUR 2027', url='https://fanpla.jp/fanplakit_news/detail/100600/', shows=S(('06-06', 'Zepp Nagoya', '愛知'), ('06-26', 'なんばHatch', '大阪'), ('06-27', 'Zepp Fukuoka', '福岡'), ('07-03', '高崎芸術劇場 スタジオシアター', '群馬'), ('07-10', 'かつしかシンフォニーヒルズ モーツァルトホール', '東京')), windows=[W('FC先行', '2026-12-30 12:00', '2027-01-13 23:59')]),
 dict(artist='宇野結也', name='宇野結也 ファンミーティング2027', url='https://unoyuya-official.bitfan.id/contents/481248', shows=S(('01-16', 'エモーシア神楽坂', '東京')), windows=[W('有料FC会員先着', '2026-12-26 12:00', '2027-01-15')]),
 dict(artist='T-SQUARE', name='T-SQUARE SPRING CONCERT in YAMAGATA', url='https://www.tsquare.jp/news/detail/100589', shows=S(('03-19', '山形テルサ テルサホール', '山形')), windows=[W('FC先行', '2027-01-16 10:00', '2027-01-21 23:59')]),
 dict(artist='Hi-Fi Un!corn', name='Hi-Fi Un!corn LIVE HOUSE TOUR -MIMINARI-', url='https://www.hifiunicorn.com/post/news_463', shows=S(('03-24', 'BIGCAT', '大阪'), ('03-25', 'THE BOTTOM LINE', '愛知'), ('03-27', 'EX THEATER ROPPONGI', '東京')), windows=[W('RaSiDo FC抽選', '2027-01-11 18:00', '2027-02-07 23:59')])]
json.dump(O, io.open(D + 'O_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
nm = lambda s: re.sub(r"[\s　・\-‐!！]", '', s or '').lower()
KW = ['ジニョク', 'FEST VAINQUEUR', 'NICOLE', 'T-SQUARE', '宇野結也', 'Hi-Fi Un!corn', 'CHAQLA', 'MIMINARI', 'DAYBREAK']
for e in C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read()):
    k = [w for w in KW if nm(w) in nm(e.get('artist')) + '|' + nm(e.get('name'))]
    if k and e['date'] >= '2026-12-31':
        print(k[0], '|', e['id'], e['genre'], e['name'][:44], e['date'], e['prefecture'][:20], '|', (e.get('links') or {}).get('official'))
        for t in e['tickets'][:7]: print('      ', t['type'][:110], '売切' if t.get('soldOut') else '')
