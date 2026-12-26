# -*- coding: utf-8 -*-
# 抜き打ちのうち売り場（FANY・e+）のページで裏が取れた分の直し（根拠＝ven/・12/27 0:33〜 に読んだ）
#  引数なし＝見るだけ／--apply＝鍵の中で index.html を書く。鎖が取り直している番号（4085 など）には触らない
import io, os, re, sys, time, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
V = lambda f: io.open('tmp/x1226/ochan/ven/' + f, encoding='utf-8').read()
E = 'https://eplus.jp/sf/detail/'
assert '予定数終了' in V('fany_0.txt') and '予定数終了' in V('fany_1.txt')
k = V('b_eplus_4447350001.txt')
for x in ('2027/2/11(木・祝)18:00', '2027/3/18(木)18:00', '2027/4/1(木)18:00'): assert x in k, x
UT = ['寺島拓篤', '鈴村健一', '谷山紀章', '宮野真守', '諏訪部順一', '下野紘', '鳥海浩輔']
for f in ('eplus_9', 'b_eplus_3603670001-P0030009P021001', 'b_eplus_3603670001-P0030010P021004', 'b_eplus_3603670001-P0030010P021003'):
    assert all(n in V(f + '.txt') for n in UT), f
assert re.search(r'1/31公演>見切れ席販売\(先着順\)\n受付期間:[^\n]+\n予定枚数終了', V('b_eplus_3603670001-P0030010P021003.txt'))
assert '当日券受付\n受付期間:2026/12/27(日)10:00～2026/12/27(日)16:30' in V('b_eplus_1426670001-P0030022P021001.txt')
assert 'DOG inThePWO' in V('eplus_8.txt').replace('\xa0', ' ')
T = '2026-12-27'

def run(s):
    p, end, A = C.locate(s); A = copy.deepcopy(A); B = {e['id']: e for e in A}
    old = copy.deepcopy(B)
    def g(i, name):
        assert name in B[i]['name'], (i, B[i]['name']); return B[i]
    def slot(e, key):
        r = [t for t in e['tickets'] if key in (t.get('url') or '') and '一般' in t['type']]; assert len(r) == 1, (e['id'], key, len(r)); return r[0]
    def ep(e, typ, date, u):
        assert not any(t.get('url') == E + u for t in e['tickets'])
        e['tickets'].append({'type': typ, 'date': date, 'startDate': '2026-12-26', 'url': E + u}); e['links']['eplus'] = e['links'].get('eplus') or E + u
    a = g(60562, '東京の陣'); slot(a, '76438').update(soldout=True, soldoutSince=T)
    a = g(60568, '新潟の陣'); t = slot(a, '76442'); t.update(soldout=True, soldoutSince=T)
    t['type'] = t['type'].replace('2/13公演', '2/13 14:00公演')
    ep(a, '先着一般発売（新潟 R9年 2/13 14:00公演）〜2/11 18:00', '2027-02-11', '4447350001-P0030004P021001')
    ep(a, '先着一般発売（新潟 R9年 2/13 17:00公演）〜2/11 18:00', '2027-02-11', '4447350001-P0030004P021002')
    a['dateLabel'] = '2027年2月13日(土) 14:00／17:00開演'
    ep(g(60571, '香川の陣'), '先着一般発売（香川 R9年 3/20公演）〜3/18 18:00', '2027-03-18', '4447350001-P0030005P021001')
    ep(g(60574, '大分の陣'), '先着一般発売（大分 R9年 4/3公演）〜4/1 18:00', '2027-04-01', '4447350001-P0030006P021001')
    # SLAPSLY：聖誕祭（12/27）と 2027年のツアー（6公演）を分ける
    a = g(29670, 'CHIYU 聖誕祭2026'); tour = [t for t in a['tickets'] if 'R9年' in t['type']]; assert len(tour) == 6 and len(a['tickets']) == 7
    n = copy.deepcopy(a); n['id'] = max(B) + 1
    a['tickets'] = [t for t in a['tickets'] if 'R9年' not in t['type']]
    a['tickets'].append({'type': '先着当日券受付（東京 12/27公演）12/27 10:00発売〜12/27 16:30', 'date': '2026-12-27', 'startDate': '2026-12-27', 'url': E + '1426670001-P0030022P021001'})
    a.update(date='2026-12-27', dateLabel='2026年12月27日(日) 17:00開演', venue='高田馬場CLUB PHASE', prefecture='東京')
    n.update(artist='SLAPSLY', name='SLAPSLY TOUR 2027 DISORDIA～LIVENOIR～', dateLabel='2027年1月30日(土)〜2027年2月28日(日) 全国ツアー', tickets=tour,
             venue='全国ツアー（EDGE ikebukuro／横浜BuzzFront／ell.SIZE／福島LIVE SQUARE 2nd LINE／稲毛K’s DREAM／渋谷REX）', verifiedAt=T)
    n['links']['eplus'] = tour[0]['url']
    A.insert(A.index(a) + 1, n)
    a = g(31880, 'lynch.'); assert len(a['venue']) == 28 or print(ascii(a['venue'])) is None; assert a['venue'].endswith('Nagoya）')
    a['venue'] = '全国ツアー（横浜BAY HALL／Zepp Nagoya／Zepp Sapporo／Zepp Fukuoka／Zepp Haneda（TOKYO））'
    g(41904, 'オズの魔法使い')['artist'] = 'Dolly／DOG inThePWO'
    a = g(54141, 'うたの☆プリンスさまっ♪'); a['artist'] = '／'.join(UT)
    r = [t for t in a['tickets'] if '見切れ席' in t['type'] and '1/31' in t['type']]; assert len(r) == 1; r[0].update(soldout=True, soldoutSince=T)
    for e in A:
        o = old.get(e['id'])
        if o != e:
            print('#####', e['id'], e['name'])
            for q in e:
                if o is None or o.get(q) != e[q]: print('  ', q, ':', e[q] if q != 'tickets' else ''.join('\n      %s | %s | %s | %s' % (t['type'], t['date'], t.get('soldout'), t.get('url')) for t in e[q]))
    y = s[:p] + C.dump(A, C.is_compact(s), '\r\n') + s[end:]
    assert C.load(y) == A and len(A) == len(old) + 1 and '\r\r\n' not in y and y.rstrip().endswith('</html>')
    return y

if '--apply' not in sys.argv:
    run(io.open('index.html', encoding='utf-8', newline='').read()); sys.exit(0)
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ven'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    sys.exit('鍵が空かない')
try:
    y = run(io.open('index.html', encoding='utf-8', newline='').read())
    io.open('index.html', 'w', encoding='utf-8', newline='').write(y); print('書いた')
finally:
    os.remove(LK)
