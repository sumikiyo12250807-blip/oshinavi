# -*- coding: utf-8 -*-
# DELETE_GATE 1＝「販売終了」は消さずに saleEnded の印。外した枠を戻す／重なった古いカード 36227（→55997）と 36751 の山形の枠（→52345）を片付ける
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
T = '2026-12-26'
M = {'soldout': True, 'soldoutSince': T, 'saleEnded': True, 'saleEndedSince': T}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_left2'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}; n = len(E)
    def back(i, ty, d):
        assert not any(t['type'] == ty for t in by[i]['tickets'])
        by[i]['tickets'].append(dict({'type': ty, 'date': d, 'startDate': d}, **M)); print('戻', i, ty)
    back(57012, '一般発売（5部・6部）（東京 R9年 2/14公演）11/28 14:00発売', '2026-11-28')
    for i, d in ((69756, '2/27'), (69757, '2/13'), (69758, '3/10')):
        back(i, 'プリセール【ぴあ×セブンイレブン】（愛知 R9年 %s公演）12/26 8:00発売' % d, T)
    t = by[55969]['tickets']; assert len(t) == 1; t[0].update(M)
    e = by[36751]
    e['tickets'] = [x for x in e['tickets'] if '山形' not in x['type']]; assert len(e['tickets']) == 3
    e.update(date='2027-02-05', dateLabel='2027年2月5日(金) 宮城 電力ホール', venue='電力ホール', prefecture='宮城')
    by[52345]['artist'] = e['artist']
    a, b = by[36227], by[55997]
    assert a['name'] == b['name'] and a['dateLabel'] == b['dateLabel'] and a['links']['corich'] == b['links']['corich']
    E = [x for x in E if x['id'] != 36227]
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '36227' not in x[x.index('NEW_ORDER'):x.index('NEW_ORDER') + 20000] and len(E) == n - 1
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    io.open('logs/removed_2026-12-26.md', 'a', encoding='utf-8').write(
        '\n## 同じ公演の2枚を1枚に（昼・ぴあがページの番号を作り直した分）\n- id36227 ティーファクトリー 『AOI』 『六号室』 ～葵上より～（1/8〜1/17 吉祥寺シアター）→ id55997 に残る\n'
        '  - 古いページ（ぴあ「公演情報が見つかりません」）https://t.pia.jp/pia/event/event.do?eventCd=2639949\n  - 今のページ（〜1/16 23:59 販売中）https://t.pia.jp/pia/event/event.do?eventCd=2645443\n'
        '- id36751 蝶の如し の山形 2/7 の枠 → id52345 に残る https://t.pia.jp/pia/event/event.do?eventCd=2640780\n')
    print('ok', len(E))
finally:
    os.remove(LK)
