# -*- coding: utf-8 -*-
# 12/19 記事の独立FC：LINDBERG の福岡 R9年 4/18 の e+ プレオーダー（12/20〜1/6）が、終わった2026年ツアーのカード 2194 に入ったまま
#   ＝2194 が期限切れで消えると福岡の枠も消える → 福岡 DRUM LOGOS のカードを新しく作って枠を移す（公式：開場16:00・開演17:00）
#   ぴあには愛知・東京・宮城しか無い（kw_lindberg.txt）・e+ の公演の抜けは0（gate_eplus_tour_shows --ids 2194）
#   神奈川 4/2・札幌 4/11・大阪 4/16 は OSHINAVI の売り場（ぴあ・e+）に出ていない＝載せない
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
os.chdir('C:/Users/user/oshinavi')
import compact_events as C
LOCK = 'tmp/x1112/index.lock'
URL = 'https://eplus.jp/sf/detail/0273960001-P0030168P021001'
t0 = time.time()
while True:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_lindberg_1219'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 1800:
            print('鍵が30分あかない'); sys.exit(2)
        time.sleep(5)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    old = next(e for e in E if e['id'] == 2194)
    fk = [t for t in old['tickets'] if t.get('url') == URL]
    if len(fk) != 1:
        print('福岡の枠が1つでない', len(fk)); sys.exit(1)
    old['tickets'] = [t for t in old['tickets'] if t.get('url') != URL]
    nid = max(e['id'] for e in E) + 1
    new = {"id": nid, "artist": "LINDBERG", "name": "LINDBERG", "date": "2027-04-18",
           "dateLabel": "2027年4月18日(日) 17:00開演", "venue": "DRUM LOGOS", "prefecture": "福岡",
           "genre": "jpop", "_genre": "jpop", "_extraGenres": [], "price": None,
           "links": {"rakuten": None, "lawson": None, "pia": None, "eplus": URL,
                     "amazon": "https://www.amazon.co.jp/s?k=LINDBERG%20CD&i=specialty-aps&srs=26200021051&tag=oshinavi0a-22"},
           "tickets": fk}
    i = next(k for k, e in enumerate(E) if e['id'] == 60583)
    E.insert(i, new)
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    out = text[:s] + C.dump(E, True, nl) + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print('福岡のカード', nid, '枠', fk[0]['type'], '／2194 の枠', len(old['tickets']))
finally:
    os.remove(LOCK)
