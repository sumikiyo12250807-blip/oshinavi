# -*- coding: utf-8 -*-
# tools/pref_from_city_word.py（12/5〜）＝夜通しの県埋め（pref_from_venue）のあとに --apply。県が空のカード（新着以外）で、会場名に「1つの県にしかない大きな街の名前」が入っているものを数える（下見・--apply で入れる）
#  抜き打ち 61113「横浜みなとみらいブロンテ」＝県が空のまま（埋める道具は東京の街の名前と、同じ会場名のほかのカードしか見ていなかった）
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
CITY = [('横浜', '神奈川'), ('川崎', '神奈川'), ('名古屋', '愛知'), ('梅田', '大阪'), ('心斎橋', '大阪'), ('難波', '大阪'), ('なんば', '大阪'),
        ('大阪', '大阪'), ('京都', '京都'), ('札幌', '北海道'), ('仙台', '宮城'), ('神戸', '兵庫'), ('博多', '福岡'), ('福岡', '福岡'),
        ('広島', '広島'), ('静岡', '静岡'), ('浜松', '静岡'), ('新潟', '新潟'), ('金沢', '石川'), ('岡山', '岡山'), ('熊本', '熊本'),
        ('鹿児島', '鹿児島'), ('那覇', '沖縄'), ('千葉', '千葉'), ('さいたま', '埼玉'), ('大宮', '埼玉'), ('高崎', '群馬'), ('宇都宮', '栃木'),
        ('水戸', '茨城'), ('長野', '長野'), ('松本', '長野'), ('岐阜', '岐阜'), ('奈良', '奈良'), ('和歌山', '和歌山'), ('高松', '香川'),
        ('松山', '愛媛'), ('高知', '高知'), ('徳島', '徳島'), ('長崎', '長崎'), ('大分', '大分'), ('宮崎', '宮崎'), ('盛岡', '岩手'),
        ('秋田', '秋田'), ('青森', '青森'), ('山形', '山形'), ('郡山', '福島'), ('富山', '富山'), ('福井', '福井'), ('甲府', '山梨'),
        ('秋葉原', '東京'), ('渋谷', '東京'), ('新宿', '東京'), ('池袋', '東京'), ('下北沢', '東京'), ('原宿', '東京'), ('六本木', '東京'), ('品川', '東京')]
NG = ['東京都', '京都市内某所を除く']   # 「東京都」に「京都」が入る
apply = '--apply' in sys.argv
o = io.open('tmp/pref_from_city_word.txt', 'w', encoding='utf-8')
def judge(v):
    if not v or '／' in v or '/' in v or 'ほか' in v or '全国' in v:
        return None
    w = v
    for n in NG:
        w = w.replace(n, '')
    hit = {p for c, p in CITY if c in w}
    return hit.pop() if len(hit) == 1 else None
def run(E):
    got = []
    for e in E:
        if e.get('genre') == 'new' or (e.get('prefecture') or '').strip():
            continue
        p = judge(e.get('venue') or '')
        if p:
            got.append((e, p))
    return got
if apply:
    LK = 'tmp/x1112/index.lock'
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'city_pref'); os.close(fd); break
        except FileExistsError:
            time.sleep(10)
    try:
        t = io.open('index.html', encoding='utf-8', newline='').read()
        s, end, E = C.locate(t)
        got = run(E)
        for e, p in got:
            e['prefecture'] = p
            e['_prefBy'] = '会場名の街の名前（12/5 抜き打ち 61113 の型）'
        t2 = t[:s] + C.dump(E, C.is_compact(t)) + t[end:]
        assert '\r\r\n' not in t2
        io.open('index.html', 'w', encoding='utf-8', newline='').write(t2)
    finally:
        os.remove(LK)
else:
    got = run(C.load(io.open('index.html', encoding='utf-8', newline='').read()))
o.write('%s %d 件\n' % ('入れた' if apply else '候補', len(got)))
for e, p in got:
    o.write('%s %s ← %s｜%s\n' % (e['id'], p, e.get('venue'), e['name'][:40]))
o.close()
