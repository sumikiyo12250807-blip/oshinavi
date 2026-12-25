# -*- coding: utf-8 -*-
# 麻倉もも：千葉 5/1 はツアー relier ではなく別公演（RENAISSANCE CLASSICS『麻倉もも PREMIUM SYMPHONIC CONCERT 2027』）
#  45255（e+ ツアー）の千葉の枠を 61363（ぴあ・千葉）へ移す／45255 に東京 2/21 の先着一般（予定枚数終了）を足す
#  根拠＝公式 classics-festival.com・trysail.jp・e+ の千葉のページ・e+ の東京のページ（書き手と独立チェックの2つの係が確かめた）
import io, os, sys, time, re
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(8):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_momo'); os.close(fd); break
    except FileExistsError:
        time.sleep(6)
else:
    sys.exit('鍵が空かない')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(h)
    a, b, ev = C.locate(h)
    D = {x['id']: x for x in ev}
    T, S = D[45255], D[61363]
    n0 = sum(len(x['tickets']) for x in ev)
    mv = [t for t in T['tickets'] if '千葉' in t['type']]
    assert len(mv) == 1 and mv[0]['url'].endswith('P0030019P021001')
    T['tickets'].remove(mv[0])
    for t in S['tickets']:
        t.setdefault('url', S['links']['pia'])
    S['tickets'].append(mv[0])
    S['links']['eplus'] = mv[0]['url']
    S['name'] = 'RENAISSANCE CLASSICS『麻倉もも PREMIUM SYMPHONIC CONCERT 2027』'
    S['extraGenres'] = sorted(set(S.get('extraGenres') or []) | {'seiyuu'})
    u21 = 'https://eplus.jp/sf/detail/3355060001-P0030017P021001'
    assert not [t for t in T['tickets'] if t['url'] == u21 and '一般' in t['type']]
    T['tickets'].append({'type': '先着一般発売（東京 R9年 2/21公演）〜2/17 18:00', 'date': '2027-02-17', 'startDate': '2026-12-12', 'url': u21, 'soldout': True, 'soldoutSince': '2026-12-25'})
    v2 = re.sub(r'／千葉県文化会館\s*大ホール）$', '）', T['venue'])
    print(ascii(T['venue'][-12:]))
    assert v2 != T['venue'] and T['prefecture'].endswith('・千葉')
    T['venue'] = v2
    T['prefecture'] = T['prefecture'][:-3]
    T['dateLabel'] = '2027年1月9日(土)〜2027年2月21日(日) 全国ツアー'; T['date'] = '2027-02-21'
    assert sum(len(x['tickets']) for x in ev) == n0 + 1
    new = h[:a] + C.dump(ev, comp, '\r\n') + h[b:]
    assert C.load(new) == ev and '\r\r\n' not in new
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    for x in (T, S):
        print(x['id'], x['name'], x['date'], x.get('endDate'), x['dateLabel'], x['prefecture'], x['venue'], x['genre'], x.get('extraGenres'), x['links'])
        for t in x['tickets']: print('   ', t)
finally:
    os.remove(LK)
