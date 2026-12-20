# -*- coding: utf-8 -*-
# 12/20 抜き打ち 組1・組2 の出演者の直し（係2人が売り場を別々に読んで一致した名前だけ）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
SET = {  # 公演名のまま・団体名だけ → 置き換え
    55687: '岩崎悠雅／西田祥／英城凛空／佐當友莉亜／宮本晃一／横山統威／二宮禎祥／柴田瑠歌／伊織夏生／岸祐二／中川将平／鈴木渉／ＵＫ／浜崎香帆／福山聖二／岩橋大／熊沢真矢／長南花歩',
    54219: 'FUJIYAMA／STREET VYBZ／GENERAL STONE／GREEN HILL',
    62088: '有栖るな',
}
ADD = {  # 今の名前のあとに足す
    64821: ['モリマリコ', '斉藤ゆき', '岩原正典', '伊藤貴子', '世理', '天野弘愛'],
    52885: ['重久義明', '松田靖弘', '吉池千秋'],
    59555: ['うるとらブギーズ', 'いぬ', '男性ブランコ', 'スクールゾーン', 'やさしいズ'],
    5465: ['茂山忠三郎'],
    21505: ['the bercedes menz', 'Novel Core', 'AFTERVOID'],
}
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1220_cast'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    for i, v in SET.items():
        e = by[i]
        assert e['artist'] == e['name'] or i == 54219 or i == 55687, (i, e['artist'])
        log.append('%d %s → %s' % (i, e['artist'], v)); e['artist'] = v
    for i, add in ADD.items():
        e = by[i]
        a = e['artist'].split('／')
        new = a + [x for x in add if x not in a]
        log.append('%d +%s' % (i, '／'.join(x for x in add if x not in a))); e['artist'] = '／'.join(new)
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
io.open(R + 'tmp/x1220/spot/fix_cast.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('直した', len(log))
