# -*- coding: utf-8 -*-
# 61860 亀井聖矢 ピアノ・リサイタル（八ヶ岳高原音楽堂 2027/4/6・4/7）
#   ぴあ eventCd=2645918 は「ご指定の公演情報が見つかりませんでした」・ぴあを名前で引いても無い
#   音楽堂の公式ページ https://www.yatsugatake.co.jp/ongakudo/concert/11444 に「2026年12月20日（日）午前10時より発売開始」・売り場は e+ https://eplus.jp/kamei-yatsugatake/ ほか
#   → ぴあの飛び先を外し、e+ の枠「12/20 10:00発売」にする（鍵の中・--dry は見るだけ）
import io, os, sys
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
DRY = '--dry' in sys.argv
LOCK = 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'fix61860'); os.close(fd)
try:
    raw = io.open('index.html', encoding='utf-8', newline='').read()
    ev = C.load(raw)
    e = [x for x in ev if x['id'] == 61860][0]
    assert len(e['tickets']) == 1 and '12/19 10:00発売' in e['tickets'][0]['type'], e['tickets']
    EP = 'https://eplus.jp/kamei-yatsugatake/'
    e['links']['pia'] = None
    e['links']['eplus'] = EP
    e['tickets'] = [{'type': '一般発売（長野 R9年 4/6〜4/7公演）12/20 10:00発売', 'date': '2026-12-20', 'startDate': '2026-12-20', 'url': EP, 'saleEndUnknown': True}]
    print('直した:', e['links'], e['tickets'])
    if not DRY:
        s_, end_, _ = C.locate(raw)
        assert C.is_compact(raw)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(raw[:s_] + C.dump(ev, True) + raw[end_:])
        print('書いた')
finally:
    os.remove(LOCK)
