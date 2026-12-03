# -*- coding: utf-8 -*-
# 12/3 抜き打ちの直し（売り場で確かめた分だけ）
#  55461 茂山狂言会＝出演者が別の回の公演名のまま → e+ の出演（13:00・15:30 の両方）
#  59944 葵トリオ＝ぴあのお気に入りの欄のメンバー3人
#  17038 めこ誕＝TIGET に札なし・中身は生誕イベント（劇ではない）→ engeki をやめて fanevent
#  49921 尾崎裕哉＝公演日の過ぎた 11/22・11/23・11/29 の枠（e+ のページも 404）を外し、会期と会場の欄を残りの回に合わせる
import io, os, re, sys, json, time, datetime
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
import gate_fields as GF
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1203/spot/fix_spot.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot1203'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    gl = re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', text, re.S)
    VALID = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', gl.group(1)))
    assert 'fanevent' in VALID
    E = C.load(text)
    by = {e['id']: e for e in E}
    OK = GF._artist_ok()
    out.write('番人M 55461 公演名と読むか=%s\n' % GF.artist_looks_like_title(by[55461], OK))
    by[55461]['artist'] = '茂山茂／茂山宗彦／茂山千五郎／茂山千之丞／茂山逸平／茂山七五三／茂山あきら／茂山竜正／茂山虎真'
    by[59944]['artist'] = '葵トリオ／小川響子／伊東裕／秋元孝介'
    e = by[17038]
    out.write('17038 genre %s extra %s\n' % (e.get('genre'), e.get('extraGenres')))
    e['genre'] = 'fanevent'
    e['_genreBy'] = '12/3 抜き打ち：TIGET に札なし・「踊ってみたにて活動している めこた。の生誕イベント」＝劇ではない'
    e = by[49921]
    past = [t for t in e['tickets'] if re.search(r'（(大阪 11/22|愛知 11/23|東京 11/29)公演）', t['type'])]
    assert len(past) == 3, past
    e['tickets'] = [t for t in e['tickets'] if t not in past]
    W = '月火水木金土日'
    d0 = datetime.date(2027, 4, 11)
    e['dateLabel'] = '%d年%d月%d日(%s)〜2027年6月20日(日) 全国ツアー' % (d0.year, d0.month, d0.day, W[d0.weekday()])
    e['venue'] = '全国ツアー（富山 SOUL POWER／なんばHatch／ヨコハマ ベイホール／Gioia Mia／京都FANJ／渋谷区文化総合センター大和田 さくらホール）'
    for t in e['tickets']:
        out.write('49921 ' + t['type'] + '\n')
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
io.open('logs/removed_2026-12-03.md', 'a', encoding='utf-8').write(
    '- id=49921 尾崎裕哉 の枠3つ（大阪 11/22・愛知 11/23・東京 11/29 公演）＝公演日が過ぎた・e+ のページも 404（12/3 抜き打ち）\n'
    '  - https://eplus.jp/sf/detail/2104690001-P0030177P021001\n'
    '  - https://eplus.jp/sf/detail/2104690001-P0030176P021001\n'
    '  - https://eplus.jp/sf/detail/2104690001-P0030175P021001\n')
out.close()
print('ok')
