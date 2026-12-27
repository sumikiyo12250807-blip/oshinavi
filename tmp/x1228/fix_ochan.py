# -*- coding: utf-8 -*-
# 12/28 1時台 おっちゃんの抜き打ち（12/27・30枚）を売り場の生のページで裏を取った分だけ直す
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C

def patch(p, a, b):
    s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
    a, b = a.replace('\n', nl), b.replace('\n', nl)
    if b in s: return
    assert s.count(a) == 1, (p, s.count(a)); s = s.replace(a, b); compile(s, p, 'exec')
    with io.open(p, 'w', encoding='utf-8', newline='') as f: f.write(s)
# お花の基金（入場券ではない）を枠にしない＝組み立てと番人の両方が使う決まり
patch('tools/build_tiget_entries.py', "r'協賛|寄付|募金|カンパ|クラウドファンディング')", "r'協賛|寄付|募金|カンパ|クラウドファンディング|(?:スタフラ|フラスタ|花)基金')")
# 名前の後ろに足した入場の注意【男性は入場できません】は、番人が公演名を見比べる時に外す
patch('tools/gate_ticketdive_slots.py', "_nk(ev['name']) != _nk(e.get('name')):", "_nk(ev['name']) != _nk(re.sub(r'【(?:男性|女性)は入場できません】$', '', e.get('name') or '')):")

P = 'https://t.pia.jp/pia/event/event.do?'; EP = 'https://eplus.jp/sf/detail/'
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
def rd():
    t = io.open('index.html', encoding='utf-8', newline='').read(); s, e_, E = C.locate(t); return t, s, e_, E
def wr(t, s, e_, E):
    t = t[:s] + C.dump(E, True, '\r\n') + t[e_:]; assert '\r\r\n' not in t
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(t)
def ep(ty, d, p, st='2026-12-27'):
    return {'type': '先着一般発売（%s' % ty, 'date': d, 'startDate': st, 'url': EP + p}
try:
    t, s, e_, E = rd(); X = {e['id']: e for e in E}; n0 = len(E)
    def stamp(e, u):
        for k in e['tickets']: k.setdefault('url', u)
    def addv(i, vs):
        e = X[i]; assert e['venue'].startswith('全国ツアー（') and e['venue'].endswith('）'), i
        for v in vs:
            if v not in e['venue']: e['venue'] = e['venue'][:-1] + '／' + v + '）'
    # 大西亜玖璃：ぴあの同じ2公演が2枚 → 61364 に1枚。イープラスの3公演を足す
    a, b = X[61364], X[66950]
    assert [k['type'] for k in a['tickets']] == [k['type'] for k in b['tickets']]
    stamp(a, P + 'eventCd=2645601'); a['links']['eplus'] = EP + '3545230001-P0030012P021001'
    a['tickets'] += [ep('神奈川 R9年 1/30 14:30公演）〜1/29 18:00', '2027-01-29', '3545230001-P0030012P021001'),
                     ep('神奈川 R9年 1/30 17:30公演）〜1/29 18:00', '2027-01-29', '3545230001-P0030014P021001'),
                     ep('神奈川 R9年 1/31公演）〜1/30 18:00', '2027-01-30', '3545230001-P0030013P021001')]
    # TAGRIGHT：北海道だけ・愛知だけのカードをツアーの1枚へ。イープラスの北海道2回・東京を足す
    g, h, n = X[5371], X[42999], X[42965]
    stamp(g, P + 'eventBundleCd=b2670377')
    assert h['tickets'][0]['type'] in [k['type'] for k in g['tickets']] and len(h['tickets']) == 1
    assert all(k.get('url') for k in n['tickets'])
    g['tickets'] += [ep('北海道 R9年 2/13 15:30公演）〜2/12 18:00', '2027-02-12', '4567770001-P0030002P021001'),
                     ep('北海道 R9年 2/13 19:30公演）〜2/12 18:00', '2027-02-12', '4567770001-P0030002P021002')] + n['tickets'] + \
                    [ep('東京 R9年 2/27公演）〜2/23 18:00', '2027-02-23', '4567770001-P0030004P021001')]
    g['links']['eplus'] = n['links']['eplus']
    addv(5371, ['Zepp Osaka Bayside', 'Zepp Fukuoka'])
    # ミスイ：会場2つ・1/8 は別の公演（3マン）なので新しいカードに
    m = X[21358]; u8 = EP + '4324220001-P0030013P021001'
    k8 = [k for k in m['tickets'] if k['url'] == u8]; assert len(k8) == 1
    m['tickets'] = [k for k in m['tickets'] if k['url'] != u8]; m['artist'] = 'ミスイ'
    addv(21358, ['BlackHole', 'EDGE ikebukuro'])
    k8[0]['startDate'] = '2026-12-05'
    new = {'id': max(X) + 1, 'artist': 'ミスイ／BLAZE／ヤミテラ', 'name': '3ヶ月連続3MAN「黒穴に入らずんば」', 'date': '2027-01-08',
           'dateLabel': '2027年1月8日(金) 東京 BlackHole', 'venue': 'BlackHole', 'prefecture': '東京', 'genre': 'rock', 'price': None,
           'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': u8, 'amazon': None}, 'tickets': k8,
           'verified': True, 'verifiedAt': '2026-12-28', '_genre': 'rock', '_extraGenres': []}
    E.append(new)
    # 出演者・名前（ぴあ・公式・会場のページの通り）
    X[41853]['artist'] = '矢部昌暉(DISH//)／佐藤弘樹／鵜飼主水／米原幸佑／大谷誠／縣豪紀／工藤大夢／松原凛／湊丈瑠／米山剛志／高岡裕貴／二葉勇(TWiN PARADOX/劇団山田ジャパン)／二葉要(TWiN PARADOX/劇団山田ジャパン)／KIMERU／磯野大／天戸拓磨／太田達也／加納義広／佐々木太一／藤村リュウト／峯孝仁／山西裕希／竜崎新大'
    X[57033]['artist'] = 'パトリック・ハーン／キアンドラ・ハワース／ギド・イェンティンス／脇園彩／与那城敬／種谷典子／渡邊仁美／伊藤達人／藤井麻美／河野鉄平／後田翔平／新堂由暁／晴雅彦／青地英幸／濱松孝行／中畑有美子／髙梨英次郎／新国立劇場合唱団／NHK東京児童合唱団／東京フィルハーモニー交響楽団'
    X[61359]['name'] = 'Rabbit Cat a cappella Live in 長井'
    c = ['大森茉利子', '金子侑加', '中野亜美', '伊崎龍次郎', '大井靖彦', '桂憲一', '熊野善啓', 'ジャスミン・イプ', '多和田任益', '原川浩明', '藤吉久美子', '山口航太', '吉田能', '中條日菜子']
    X[64888]['_cast'] = c; X[64888]['artist'] = '／'.join(['あやめ十八番'] + c)
    # 会場の欄（ぴあのまとめページの会場の一覧の通り）
    addv(51842, ['浜離宮朝日ホール', '横浜みなとみらいホール 小ホール', '長野市芸術館 リサイタルホール'])
    addv(53766, ['カナモトホール', '函館サーモン・まるなまホール 大ホール', '成田国際文化会館 大ホール'])
    addv(57000, ['御園座', '博多座']); X[57000]['prefecture'] = '東京・大阪・愛知・福岡'
    addv(58961, ['Zepp Nagoya', '日置市伊集院文化会館'])
    # 東京女子プロレス：GRAND PRINCESS '27 にぴあの一般発売を足す・県が空の3枚（会場の欄に東京・愛知と書いてある）
    for i, pr in ((71246, '東京'), (66161, '東京'), (67095, '愛知')):
        e = X[i]; assert not e['prefecture'] and e['venue'].startswith(pr + '・'), i
        e['prefecture'] = pr
        for k in e['tickets']: k['type'] = k['type'].replace('（R9年 ', '（%s R9年 ' % pr, 1)
    X[71246]['links']['pia'] = P + 'eventCd=2693223'
    X[71246]['tickets'].append({'type': '一般発売（東京 R9年 3/21 14:00公演）〜3/19 23:59', 'date': '2027-03-19', 'startDate': '2026-12-27', 'url': P + 'eventCd=2693223'})
    # 無銭・全グループ（売り場「男性の方の入場を禁止いたします」）
    if '入場できません' not in X[65668]['name']: X[65668]['name'] += '【男性は入場できません】'
    rm = {66950, 42999, 42965}
    E = [e for e in E if e['id'] not in rm]; assert len(E) == n0 - 2 and len({e['id'] for e in E}) == len(E)
    fund = [e['id'] for e in E if any('スタフラ' in k['type'] for k in e['tickets'])]
    wr(t, s, e_, E)
    ids = ','.join(map(str, sorted({65668, 70733, 67818, 70726} | set(fund))))
    r = subprocess.run([sys.executable, 'tools/heal_ticketdive.py', '--ids', ids, '--apply'], env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    assert r.returncode == 0
    t, s, e_, E = rd(); wr(t, s, e_, E); X = {e['id']: e for e in E}
finally:
    os.remove(LK)
io.open('tmp/x1228/fix_ids.txt', 'w').write(ids)
print('新しいカード', new['id'], 'カード', len(E), 'TicketDive', ids)
for i in list(map(int, ids.split(','))) + [61364, 5371, new['id'], 71246]:
    print(i, X[i]['name'], [k['type'] + ('（売切）' if k.get('soldout') else '') for k in X[i]['tickets']])
io.open('logs/removed_2026-12-28.md', 'a', encoding='utf-8').write('''
## 12/28 1時台 同じ公演の重なりを1枚に（tmp/x1228/fix_ochan.py・おっちゃんの抜き打ち）
- 66950 大西亜玖璃（2027.1.30・1.31 ランドマークホール）→ 61364：ぴあの同じ2公演・枠も締切も同じ
  - https://t.pia.jp/pia/event/event.do?eventBundleCd=b2672960 → https://t.pia.jp/pia/event/event.do?eventCd=2645601
- 42999 TAGRIGHT（2027.2.13 Zepp Sapporo）→ 5371：ツアーのカードに同じ枠がある
  - https://t.pia.jp/pia/event/event.do?eventCd=2630899 → https://t.pia.jp/pia/event/event.do?eventBundleCd=b2670377
- 42965 TAGRIGHT（2027.2.23 Zepp Nagoya・イープラス）→ 5371：枠は全部ツアーのカードへ移した
  - https://eplus.jp/sf/detail/4567770001-P0030005P021001
''')
