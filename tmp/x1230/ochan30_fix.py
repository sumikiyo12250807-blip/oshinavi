# -*- coding: utf-8 -*-
# 12/30 おっちゃんの報告＝ファンクラブ先行9組（公式ページで確かめた・fc30_*.txt）＋五十嵐紅「シネマ2027」の重なり＋福岡ジルベスターの会場名
#   python ochan30_fix.py [--apply]
import datetime, glob, io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'; TODAY = '2026-12-30'
W = '月火水木金土日'
def md(d): y, m, x = map(int, d.split('-')); return ('R9年 ' if y == 2027 else '') + '%d/%d' % (m, x)
def jp(d): x = datetime.date.fromisoformat(d); return '%d年%d月%d日(%s)' % (x.year, x.month, x.day, W[x.weekday()])
def span(a, b): return jp(a) if a == b else jp(a) + '〜' + jp(b)
def slot(head, sh, st, en, url):
    a, b = sh[0][0], sh[-1][0]; p = '・'.join(dict.fromkeys(s[1] for s in sh)); q = md(a) if a == b else md(a) + '〜' + md(b).replace('R9年 ', '')
    assert st[:10] <= TODAY
    return {'type': '%s（%s %s公演）〜%s %s' % (head, p, q, md(en[:10]), en[11:]), 'date': en[:10], 'startDate': st[:10], 'url': url}
def card(art, name, g, sh, wins):
    pf = list(dict.fromkeys(s[1] for s in sh)); vn = list(dict.fromkeys(s[2] for s in sh)); a, b = sh[0][0], sh[-1][0]
    return {'artist': art, 'name': name, 'date': b, 'dateLabel': span(a, b) + ' ' + '・'.join(pf) + (' ' + vn[0] if len(vn) == 1 else ''), 'venue': vn[0] if len(vn) == 1 else '全国ツアー（%s）' % '／'.join(vn),
            'prefecture': '・'.join(pf), 'genre': g, '_genre': g, '_extraGenres': [], 'price': None, 'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': wins[0][4]},
            'tickets': [slot(h, s or sh, st, en, u) for h, s, st, en, u in wins], 'verified': True, 'verifiedAt': TODAY, '_srcgenre': 'official:', '_genreBy': 'FC先行＝出演者で決めた（memory project_fc_presale_public ①）'}
F = 'ファンクラブ先行（会員限定・%s）'; T = 'https://tixplus.jp/feature/ikonoijoy_birthday%s/'; V = '都内某所（会場は当選した人にだけ案内）'
# 生誕祭のページの「OCEANS with 手越祐也」「2022年7月14日」は HTML のコメントの中（ひな形の残り）＝載せない
IK = '生誕祭イベント～supported by IKONOIJOY Puzzle～ '
def ik(art, nm, day, st, en, key, second, who):
    return card(art, IK + nm, 'idol', [(day, '東京', V)], [(F % (who + '・550円コース' + ('・2次' if second else '') + '・抽選'), None, st, en, T % key)])
N = 'https://www.nogizaka46.com/s/n46/news/detail/102537'; I = 'https://tsubasa-imai-alas.com/news/detail/100601'
i1, i2 = ('2027-01-31', '東京', '全電通ホール'), ('2027-02-13', '大阪', 'ナレッジシアター')
NEW = [
 card('乃木坂46', '乃木坂46 15th YEAR BIRTHDAY LIVE at ARIAKE ARENA', 'idol', [('2027-02-17', '東京', '有明アリーナ'), ('2027-02-22', '東京', '有明アリーナ')],
      [('モバイル会員先行（会員限定・抽選）', None, '2026-12-27 12:00', '2027-01-03 23:59', N), ('のぎ動画プレミアムシート先行（会員限定・抽選・1人1枚）', None, '2026-12-27 12:00', '2027-01-03 23:59', N)]),
 ik('髙松瞳(＝LOVE)／佐々木舞香(＝LOVE)', '髙松瞳 17:00／佐々木舞香 20:00', '2027-01-14', '2026-12-29 16:00', '2027-01-03 23:59', '202701_03', True, '＝LOVE Official Fan Club'),
 ik('天野香乃愛(≒JOY)／藤沢莉子(≒JOY)', '天野香乃愛 15:00／藤沢莉子 18:00', '2027-01-22', '2026-12-29 16:00', '2027-01-03 23:59', '202701_04', True, '≒JOY Official Fan Club'),
 ik('大場花菜(＝LOVE)／本田珠由記(≠ME)', '大場花菜 17:00／本田珠由記 20:00', '2027-02-10', '2026-12-29 17:00', '2027-01-21 23:59', '202702_01', False, '大場は＝LOVE、本田は≠ME の Official Fan Club'),
 ik('山田杏佳(≒JOY)／村山結香(≒JOY)／髙橋舞(≒JOY)', '山田杏佳 15:00／村山結香 17:00／髙橋舞 20:00', '2027-02-17', '2026-12-29 17:00', '2027-01-21 23:59', '202702_02', False, '≒JOY Official Fan Club'),
 card('MADKID／鮫島一六三(BANBANBAN)', 'MADKID ファンクラブ限定イベント“AXCEL MEETING”', 'jpop', [('2027-02-23', '東京', '渋谷音楽堂')], [(F % '抽選', None, '2026-12-22 18:00', '2027-01-04 23:59', 'https://columbia.jp/artist-info/madkid/live/95066.html')]),
 card('SUI／田村升吾／矢田悠祐／内藤大希／福島海太／大野紘幸／広井雄士／高梨怜／中川月碧', '10th Anniversary SUI Event 2027', 'fanevent', [('2027-03-21', '東京', 'ニッショーホール')],
      [(F % 'FC有料会員・抽選・同伴者は会員でなくても可', None, '2026-12-26 13:00', '2027-01-11 23:59', 'https://pushup.tokyo/sui2027/')]),
 card('TWiiNE', 'TWiiNE Greeting Event「ViViD」', 'idol', [('2027-03-30', '神奈川', '横浜アリーナ'), ('2027-03-31', '神奈川', '横浜アリーナ')], [(F % 'FAMILY CLUB・抽選', None, '2026-12-28 12:00', '2027-01-14 12:00', 'https://starto.jp/s/p/live/10643')]),
 card('今井翼', '今井翼 ファンクラブ会員限定イベント ALA[s] event『Habitación de ALA』vol.6・vol.7', 'fanevent', [i1, i2],
      [(F % 'ALA[s]・2次・先着', [i1], '2026-12-25 18:00', '2027-01-30 23:59', I), (F % 'ALA[s]・2次・先着', [i2], '2026-12-25 18:00', '2027-02-12 23:59', I)])]
CIN = {60748: 'A', 60749: 'A', 43039: 'A', 43040: 'A', 43041: 'C', 43042: 'B', 43043: 'B'}   # 五十嵐紅トリオ シネマ2027：同じぴあのページが 27856 にもある
watch = set()
for f in glob.glob('tools/pickup_articles.json') + glob.glob('pickup*/pickup_articles.json'): watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
if AP:
    for _ in range(25):
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan30'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); X = {e['id']: e for e in E}; n0 = len(E)
    have = {t.get('url') for e in E for t in e['tickets']}
    for c in NEW: assert c['links']['official'] not in have, c['name']
    big = X[27856]; bu = {t['url']: t for t in big['tickets'] if t.get('url')}
    for i, p in CIN.items():
        e = X[i]; assert '%sプログラム' % p in e['name'] and i not in watch
        for t in e['tickets']:
            b = bu[t.get('url') or e['links']['pia']]; q = lambda x: (x['date'], x.get('startDate') if (x.get('startDate') or '') > TODAY else None, bool(x.get('soldout'))); assert q(b) == q(t), (i, t, b)
            if '【' not in b['type']: b['type'] = b['type'].replace('（', '【%sプログラム】（' % p, 1)
            else: b['type'] = b['type'].replace('【%s】' % p, '【%sプログラム】' % p)
            assert '【%sプログラム】' % p in b['type']
        extra = {k: v for k, v in e.items() if k not in big and v}; print('  寄せる', i, e['name'], '／寄せ先にない欄', extra)
    f = X[24219]; assert f['venue'] == 'キャナルシティ劇場'; f['venue'] = 'クラフティア劇場（旧キャナルシティ劇場）'; f['dateLabel'] = f['dateLabel'].replace('キャナルシティ劇場', f['venue'])
    nid = max(X); add = []
    for c in NEW: nid += 1; add.append({'id': nid, **c})
    names = {i: (X[i]['name'], X[i]['links']['pia']) for i in CIN}
    E = [e for e in E if e['id'] not in CIN] + add; assert len(E) == n0 - len(CIN) + len(add)
    for e in [big, f] + add:
        print('■', e['id'], e['genre'], '｜', e['artist'][:80], '｜', e['name'], '｜', e['dateLabel'], '｜', e['venue'][:60])
        for t in e['tickets']: print('     ', t['type'], t['date'], (t.get('url') or '')[-45:])
    print(n0, '→', len(E))
    if AP:
        new = s[:a] + C.dump(E, True, '\r\n') + s[z:]; C.check(s, new, E); assert '\r\r\n' not in new
        for i in CIN: assert not re.search(r'NEW_ORDER\s*=\s*\[[^\]]*\b%d\b' % i, new), i
        with io.open('index.html', 'w', encoding='utf-8', newline='') as g: g.write(new)
        io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write('\n## 2026-12-30 夜 ツアーのカードと同じぴあのページだった1公演のカード %d件（枠は id27856 に全部ある）\n\n' % len(CIN) + ''.join('- id%d %s → id27856 に寄せた %s\n' % (i, n, u) for i, (n, u) in names.items()))
        io.open('logs/assigned_2026-12-30.md', 'a', encoding='utf-8').write('\n## 12/30 夜 ファンクラブ先行（おっちゃんの報告＋公式ページで確かめた） %d件\n' % len(add) + ''.join('- id=%d %s → %s\n' % (c['id'], c['name'], c['genre']) for c in add))
        print('書いた')
finally:
    if AP: os.remove(LK)
