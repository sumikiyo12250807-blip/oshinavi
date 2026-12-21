# -*- coding: utf-8 -*-
# 12/21 抜き打ちの直し（抜き打ちの係と、別の係の読み直しが一致した分だけ）
#  出演者：43374・66286・45092・53532 に足す／63829 公演名のまま → 音夢セツナ
#  64211：ぴあの一般発売が「予定枚数終了」＝売り切れの印・ぴあの札「クラシック フェスティバル・ガラコンサート」＝classic を足す
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
SET = {63829: '音夢セツナ'}
ADD = {
    43374: ['ダブルヒガシ', '男性ブランコ', 'ダンビラムーチョ', 'ツートライブ', 'はりけ～んず', 'フースーヤ', '小籔千豊'],
    66286: ['フェアリーシモ', 'マスクシャトン', '六三橋駿炸'],
    45092: ['テレビ大陸音頭', 'どついたるねん'],
    53532: ['ヤマジカズヒデ', 'KAZI', '穴井仁吉', '細海魚'],
}
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1221'); os.close(fd); break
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
        assert e['artist'] == e['name'], (i, e['artist'])
        log.append('%d %s → %s' % (i, e['artist'], v)); e['artist'] = v
    for i, add in ADD.items():
        e = by[i]
        a = e['artist'].split('／')
        a = [x for x in a if x != 'and more！！！']
        new = a + [x for x in add if x not in a]
        log.append('%d +%s' % (i, '／'.join(x for x in add if x not in e['artist'].split('／')))); e['artist'] = '／'.join(new)
    e = by[64211]
    t = e['tickets'][0]
    assert t['type'].startswith('一般発売') and not t.get('soldout')
    t['soldout'] = True; t['soldoutSince'] = '2026-12-21'
    if 'classic' not in (e.get('_extraGenres') or []):
        e['_extraGenres'] = (e.get('_extraGenres') or []) + ['classic']
    log.append('64211 一般発売に売り切れの印・classic を足した')
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
io.open(R + 'tmp/x1221/spot/fix_spot21.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
