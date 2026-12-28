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
#  🆕12/12 抜き打ち 64358「秋葉原Galaxy / SOUNDNOTE AKIHABARA／…」＝会場が2つ（「/」入り）で読み飛ばしていた
#   → 「/」「／」で切った会場の1つ1つが、どれも同じ1つの県に当たる時だけ入れる（英字の街の名前も見る）
CITY += [('AKIHABARA', '東京'), ('SHIBUYA', '東京'), ('SHINJUKU', '東京'), ('IKEBUKURO', '東京'), ('SHIMOKITAZAWA', '東京'), ('HARAJUKU', '東京'),
         ('ROPPONGI', '東京'), ('UMEDA', '大阪'), ('SHINSAIBASHI', '大阪'), ('NAMBA', '大阪'), ('YOKOHAMA', '神奈川'), ('NAGOYA', '愛知'),
         ('SAPPORO', '北海道'), ('SENDAI', '宮城'), ('FUKUOKA', '福岡'), ('HAKATA', '福岡'), ('KOBE', '兵庫'), ('KYOTO', '京都'), ('HIROSHIMA', '広島')]
NG = ['東京都', '京都市内某所を除く']   # 「東京都」に「京都」が入る
apply = '--apply' in sys.argv
o = io.open('tmp/pref_from_city_word.txt', 'w', encoding='utf-8')
def judge1(w):
    for n in NG:
        w = w.replace(n, '')
    w = w.upper()
    hit = {p for c, p in CITY if c.upper() in w}
    return hit.pop() if len(hit) == 1 else None
def judge(v):
    if not v or 'ほか' in v or '全国' in v:
        return None
    parts = [x.strip() for x in re.split(r'[／/]', v) if x.strip()]
    ps = {judge1(x) for x in parts}
    return ps.pop() if len(ps) == 1 and None not in ps else None
#  🆕2026-12-28 抜き打ち 60179「…-静岡-」＝会場名に街の名が無く、公演名に「○○公演／○○編／【○○】／in ○○」とある型。
#   その形で書いてある地名だけを見る（公演名のただの地名は見ない）。会場が書いていない分・地名が2つの県に割れる分は入れない
_PL = '|'.join(sorted({c for c, p in CITY if re.match(r'[ぁ-ん一-龥]', c)} | {p for c, p in CITY} | {'愛知', '沖縄', '三重', '埼玉', '兵庫', '滋賀', '栃木', '群馬', '茨城', '山梨', '香川', '愛媛', '石川', '宮城', '岩手'}, key=len, reverse=True))
_NM = re.compile(r'(?:(%s)(?:単独公演|公演|出張編|編|大会)|[【〔\-](%s)[】〕\-]|\bin (%s)(?![一-龥]))' % (_PL, _PL, _PL))
def judge_name(name, venue):
    if not venue or re.search(r'未定|配信|オンライン|ほか|全国|[／/]|WEB|Vimeo|Instagram', venue, re.I):
        return None
    hit = {dict(CITY).get(w, w) for m in _NM.finditer(name or '') for w in m.groups() if w}
    return hit.pop() if len(hit) == 1 else None
def run(E):
    got = []
    for e in E:
        if e.get('genre') == 'new' or (e.get('prefecture') or '').strip():
            continue
        p = judge(e.get('venue') or '') or judge_name(e.get('name') or '', e.get('venue') or '')
        if p:
            got.append((e, p))
    return got
if apply:
    LK = 'tmp/x1112/index.lock'
    while '--nolock' not in sys.argv:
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
        if '--nolock' not in sys.argv:
            os.remove(LK)
else:
    got = run(C.load(io.open('index.html', encoding='utf-8', newline='').read()))
o.write('%s %d 件\n' % ('入れた' if apply else '候補', len(got)))
for e, p in got:
    o.write('%s %s ← %s｜%s\n' % (e['id'], p, e.get('venue'), e['name'][:40]))
o.close()
