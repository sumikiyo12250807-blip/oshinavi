# -*- coding: utf-8 -*-
# 12/29 おっちゃんの抜き打ち30件＋ファンクラブ先行8件＝売り場・公式のページで裏が取れた分だけ直す
#   python ochan29_fix.py [--apply]
import copy, datetime, glob, html, io, json, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'; TODAY = '2026-12-29'; VJ = 'tmp/x1229/wannyan_venue.json'
W = '月火水木金土日'
def md(d): y, m, x = map(int, d.split('-')); return ('R9年 ' if y == 2027 else '') + '%d/%d' % (m, x)
def jp(d): x = datetime.date.fromisoformat(d); return '%d年%d月%d日(%s)' % (x.year, x.month, x.day, W[x.weekday()])
def span(a, b): return jp(a) if a == b else jp(a) + '〜' + jp(b)
def slot(head, sh, st, en, url):
    a, b = sh[0][0], sh[-1][0]; p = '・'.join(dict.fromkeys(s[1] for s in sh)); q = md(a) if a == b else md(a) + '〜' + md(b).replace('R9年 ', '')
    e = md(en[:10]) + ' ' + en[11:]
    return {'type': '%s（%s %s公演）%s' % (head, p, q, '〜' + e if st[:10] <= TODAY else '%s %s発売 〜%s' % (md(st[:10]), st[11:], e)), 'date': en[:10], 'startDate': st[:10], 'url': url}
F = 'ファンクラブ先行（会員限定・%s）'; QB = 'https://clubofqb.com/s/fc08/ticket/list?ct=ticket'
def card(art, name, sh, wins):
    pf = list(dict.fromkeys(s[1] for s in sh)); vn = list(dict.fromkeys(s[2] for s in sh)); a, b = sh[0][0], sh[-1][0]
    return {'artist': art, 'name': name, 'date': b, 'dateLabel': span(a, b) + ' ' + '・'.join(pf) + (' ' + vn[0] if len(vn) == 1 else ''), 'venue': vn[0] if len(vn) == 1 else '全国ツアー（%s）' % '／'.join(vn),
            'prefecture': '・'.join(pf), 'genre': 'jpop', '_genre': 'jpop', '_extraGenres': [], 'price': None, 'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': wins[0][3]},
            'tickets': [slot(h, sh, s, e, u) for h, s, e, u in wins], 'verified': True, 'verifiedAt': TODAY, '_srcgenre': 'official:', '_genreBy': 'FC先行＝出演者で決めた（memory project_fc_presale_public ①）'}
NEW = [
 card('@onefive', '@onefive日本武道館LIVE2027（仮）', [('2027-10-10', '東京', '日本武道館')], [(F % '@fifth会員・抽選', '2026-12-24 12:00', '2027-01-05 23:59', 'https://onefive-web.jp/news/detail.php?id=1137192')]),
 card('@onefive／カナメストーン／でか美ちゃん／夏焼雅／ばってん少女隊／WHITE SCORPION', 'DASH BASH FES 2027 presented by @onefive', [('2027-02-23', '東京', 'TACHIKAWA STAGE GARDEN')],
      [(F % '@fifth会員・抽選', '2027-01-01 12:00', '2027-01-12 23:59', 'https://onefive-web.jp/news/detail.php?id=1138108')]),
 card('NOA', 'NOA 2027 TOUR"CLEAN+NOISE" WHAT’S YOURS?', [('2027-02-26', '北海道', 'cube garden'), ('2027-02-28', '宮城', 'Rensa'), ('2027-03-13', '広島', 'BLUE LIVE HIROSHIMA'), ('2027-03-14', '福岡', 'DRUM LOGOS'),
      ('2027-03-28', '大阪', 'GORILLA HALL OSAKA'), ('2027-04-04', '東京', 'SGC HALL ARIAKE')], [(F % 'NOANA会員・抽選・同行者は会員でなくても可', '2026-12-21 22:00', '2027-01-08 23:59', 'https://noamusic.jp/live/detail.php?id=62')]),
 card('けいたろう', 'けいたろう リリースツアー2027「全国投げ銭旅」（入場無料・投げ銭制）', [('2027-05-23', '東京', '町田The Play House'), ('2027-05-30', '福岡', '福岡UTERO'), ('2027-06-13', '大阪', '京橋ライブハウスArc'), ('2027-06-20', '静岡', '浜松FORCE'),
      ('2027-07-04', '愛知', '今池3STAR'), ('2027-07-25', '宮城', 'LIVE HOUSE enn 2nd'), ('2027-08-15', '栃木', 'Utsunomiya HELLO DOLLY'), ('2027-08-29', '茨城', 'mito LIGHT HOUSE'), ('2027-09-11', '埼玉', '大宮ソニックシティ小ホール'), ('2027-10-02', '東京', '町田市民ホール')],
      [(F % 'けいたろう会・抽選・同行者は会員でなくても可', '2027-01-03 20:00', '2027-01-10 23:59', 'https://keitarock.bitfan.id/contents/488374')]),
 card('女王蜂', '女王蜂 単独ツアー2027「暴露暴露」', [('2027-04-11', '熊本', '熊本B.9V1'), ('2027-04-24', '香川', '高松festhalle'), ('2027-04-25', '広島', 'BLUE LIVE HIROSHIMA'), ('2027-05-07', '新潟', '新潟LOTS'), ('2027-05-15', '宮城', '仙台GIGS'), ('2027-06-05', '沖縄', '桜坂CENTRAL')],
      [(F % 'CLUB OF qb・抽選', '2026-12-26 20:00', '2027-01-11 23:59', QB)])]
HACHI = [('2027-04-02', '愛知', 'Zepp Nagoya'), ('2027-04-09', '福岡', 'Zepp Fukuoka'), ('2027-04-16', '北海道', 'Zepp Sapporo'), ('2027-05-11', '東京', 'Zepp Haneda(TOKYO)'), ('2027-05-23', '大阪', 'なんばHatch'), ('2027-05-27', '東京', 'Zepp Haneda(TOKYO)')]
watch = set()
for f in glob.glob('tools/pickup_articles.json') + glob.glob('pickup*/pickup_articles.json'): watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
if not os.path.exists(VJ):   # e+ の公演ページから会場の名前を読む
    V = {}
    for t in {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}[21294]['tickets']:
        if t['date'] < '2026-12-30': continue
        h = urllib.request.urlopen(urllib.request.Request(t['url'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))); V[t['url']] = re.search(r'\)に([^。]{1,60}?)\([^()]{2,5}\)で行われる', x).group(1); time.sleep(3)
    json.dump(V, io.open(VJ, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
V = json.load(io.open(VJ, encoding='utf-8'))
if AP:
    for _ in range(20):
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan29'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); X = {e['id']: e for e in E}; n0 = len(E); gone = {}; show = []
    def one(i, f):
        q = [t for t in X[i]['tickets'] if f(t)]; assert len(q) == 1, (i, len(q)); return q[0]
    def sold(t): t['soldout'] = True; t['soldoutSince'] = TODAY
    # a flood of circle：12/29 恵比寿は別の公演＝当日券をそのカードへ。残りのツアーは e+ とぴあを1枚に
    A, B = X[1334], X[6979]; t = one(6979, lambda t: t['type'].startswith('先着当日券（東京 12/29')); t['type'] = '先着当日券（東京 12/29 19:00公演）〜12/29 21:30'; X[24377]['tickets'].append(t); X[24377]['links']['eplus'] = t['url']
    X[24377]['name'] = 'a flood of circle「ハートマーク刺繍してやるよ、ちょっと忘れっぽい魂に」'
    A['tickets'] += [x for x in B['tickets'] if '12/29' not in x['type'].split('公演')[0]]; A['links']['eplus'] = one(6979, lambda t: t['type'].startswith('先着一般発売（東京 R9年 1/24'))['url']
    A['venue'] = B['venue']; A['_extraGenres'] = sorted(set(A.get('_extraGenres') or []) | {'rock'}); gone[6979] = 1334
    # わんちゃんわんわん：3つの公演が1枚に混ざっていた＝e+ の公演名どおりに分ける
    e = X[21294]; T = [t for t in e['tickets'] if t['date'] >= '2026-12-30']; assert len(T) == 10
    def part(c, name, ts):
        ds = []; pf = []
        for t in ts:
            m = re.search(r'（(\S+) R9年 (\d+)/(\d+) ', t['type']); ds.append('2027-%02d-%02d' % (int(m.group(2)), int(m.group(3)))); pf.append(m.group(1))
            t['type'] = re.sub(r'12/29 20:00発売$', '〜%d/%d %02d:00' % (int(m.group(2)), int(m.group(3)), int(re.search(r' (\d+):00公演', t['type']).group(1)) + 1), t['type']); assert '〜' in t['type']
            if t.get('startDate') == TODAY: t.pop('startDate')
        pf = list(dict.fromkeys(pf)); vn = [V[t['url']] for t in ts]
        c.update(name=name, tickets=ts, date=max(ds), dateLabel=span(min(ds), max(ds)) + ' ' + '・'.join(pf) + (' ' + vn[0] if len(ts) == 1 else ''), venue=vn[0] if len(ts) == 1 else '全国ツアー（%s）' % '／'.join(vn), prefecture='・'.join(pf))
        c['links'] = {**c['links'], 'eplus': ts[0]['url']}; return c
    g = lambda i: int(re.search(r'P00(\d+)P', T[i]['url']).group(1)); assert [g(i) for i in range(10)] == [30098, 30099, 30100, 30110, 30112, 30113, 30114, 30115, 30116, 30117]
    c2, c3 = copy.deepcopy(e), copy.deepcopy(e); w = 'わんちゃんわんわんねこにゃんにゃん '
    part(e, w + '6th ANNIVERSARY TOUR「BOUQUET～今愛を～」', T[:3]); part(c2, w + 'ぺるしゃ御来光星誕祭2027', T[3:4]); part(c3, w + 'カッ飛ばせ新生活応援ツアー', T[4:])
    # マッチ de SHOW 明治座：ぴあと e+ を1枚に（どちらも売り切れ）
    X[31139]['tickets'] += X[53677]['tickets']; X[31139]['links']['eplus'] = X[53677]['links']['eplus']; X[31139]['artist'] = X[53677]['artist']; gone[53677] = 31139
    # 宝塚雪組 大阪：CoRich の「11/22 発売」は東京の発売日＝公式の大阪は 10/31。ぴあのカードに寄せる
    X[5598]['links']['corich'] = X[64744]['links']['corich']; gone[64744] = 5598
    # クレヨンしんちゃん：e+ の新年の券は 1/1〜2/28 の期間中有効・年内の券は 10/24〜12/31
    e = X[54979]; one(54979, lambda t: '10/24公演' in t['type'])['type'] = '先着一般発売（兵庫 10/24〜12/31公演）〜12/29 20:00'; one(54979, lambda t: '1/1公演' in t['type'])['type'] = '先着一般発売（兵庫 R9年 1/1〜2/28公演）〜2/26 20:00'
    e['date'] = '2027-02-28'; e['dateLabel'] = '2026年10月24日(土)〜2027年2月28日(日) 兵庫 クレヨンしんちゃんアドベンチャーパーク'
    sold(one(70755, lambda t: t['type'].startswith('一般発売')))   # FANY 全席指定 前売「予定数終了」
    one(43230, lambda t: '当日券価格' in t['type'])['type'] = '先着一般発売(当日券価格)（東京 12/29 19:30公演）〜12/29 18:00'
    e = X[63494]; assert e['artist'].startswith('Trail Riot／') and e['prefecture'] == ''; e['artist'] = 'ゆきの（' + e['artist'].replace('Trail Riot', 'Trail Riot）', 1); e['prefecture'] = '京都'; t = one(63494, lambda t: True); t['type'] = t['type'].replace('（12/30', '（京都 12/30')
    assert X[71544]['artist'] == 'NMB48'; X[71544]['artist'] = 'NMB48／青原優花／石山千尋／板垣心和／衣笠彩実／坂下真心／坂田心咲／桜田彩叶／竹田京加／龍本弥生／中川朋香／西田帆花／福野杏実／松岡さくら／宮本杏海／村井悠莉／山口美桜'
    # 大たまごっち展（福岡三越）：1つの展覧会の券が6枚に分かれていた
    A = X[42587]; A['name'] = A['artist'] = '30周年記念 大たまごっち展'
    for t in A['tickets']: t.setdefault('url', A['links']['pia'])
    for i in range(42588, 42593):
        for t in X[i]['tickets']: t.setdefault('url', X[i]['links']['pia']); A['tickets'].append(t)
        gone[i] = 42587
    # 女王蜂
    qs = [('2027-02-05', '大阪', ''), ('2027-02-12', '神奈川', '')]; X[66524]['tickets'].insert(0, slot(F % 'CLUB OF qb・2次・抽選・同行者も会員', qs, '2026-12-24 12:00', '2027-01-06 23:59', QB))
    e = X[73289]; h = card('女王蜂／フレデリック／[Alexandros]／THE ORAL CIGARETTES／LiSA', '女王蜂主催 対バンツアー「蜜蜂ナイト6」', HACHI, [(F % 'CLUB OF qb・抽選', '2026-12-26 20:00', '2027-01-11 23:59', QB)])
    for t in e['tickets']: t.setdefault('url', e['links']['pia'])
    e['tickets'] = h['tickets'] + e['tickets']; e['links']['official'] = QB
    for k in ('artist', 'name', 'date', 'dateLabel', 'venue', 'prefecture'): e[k] = h[k]
    assert not (set(gone) & watch), set(gone) & watch
    nid = max(X); add = []
    for c in [c2, c3] + NEW: nid += 1; c = {**c, 'id': nid}; add.append({'id': nid, **{k: v for k, v in c.items() if k != 'id'}})
    names = {i: X[i]['name'] for i in gone}; E = [e for e in E if e['id'] not in gone] + add; assert len(E) == n0 - len(gone) + len(add)
    for e in [x for x in E if x['id'] in {1334, 24377, 21294, 31139, 5598, 54979, 70755, 43230, 63494, 71544, 42587, 66524, 73289}] + add:
        print('■', e['id'], e['genre'], '｜', e['artist'][:70], '｜', e['name'], '｜', e['dateLabel'], '｜', e['venue'][:120], '｜', e['prefecture'])
        for t in e['tickets']:
            if t['date'] >= TODAY: print('     ', t['type'], t['date'], t.get('startDate', ''), '売切' if t.get('soldout') else '', (t.get('url') or '')[-42:])
    print('外す', gone, n0, '→', len(E))
    if AP:
        new = s[:a] + C.dump(E, True, '\r\n') + s[z:]; C.check(s, new, E); assert '\r\r\n' not in new
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(new)
        io.open('logs/removed_2026-12-29.md', 'a', encoding='utf-8').write('\n## 2026-12-29 夜 おっちゃんの報告＝同じ公演を1枚に %d件（64744 の枠は発売日が違っていたので移していない・ほかの枠は寄せ先に残る）\n\n' % len(gone) + ''.join('- id%d %s → id%d に寄せた\n' % (i, names[i], b) for i, b in gone.items()))
        io.open('logs/assigned_2026-12-29.md', 'a', encoding='utf-8').write('\n## 12/29 夜 ファンクラブ先行（おっちゃんの報告＋公式ページで確かめた）と、混ざっていたカードを分けた分 %d件\n' % len(add) + ''.join('- id=%d %s → %s\n' % (c['id'], c['name'], c['genre']) for c in add))
        print('書いた')
finally:
    if AP: os.remove(LK)
