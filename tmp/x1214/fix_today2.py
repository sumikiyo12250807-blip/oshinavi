# -*- coding: utf-8 -*-
# 12/14 昼：今日発売の番人が止めた2枠
#  66396 IKKO 65th Birthday Live＝ぴあの公演ページに「予定枚数終了」→ 売り切れの印（消さない）・飛び先にぴあのページ
#  60992 STARDOM AWARD Day1 闇ノ撮影会＝ぴあのページが「公演情報が見つかりませんでした」・名前で探しても出ない
#        → 裏が取れないので弱いほう＝販売終了の印（消さない・夜にもう一度売り場を見る）
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today2'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n = 0
    for e in E:
        if e['id'] == 66396:
            for t in e['tickets']:
                if t.get('startDate') == '2026-12-14':
                    t['soldout'] = True; t['soldoutSince'] = '2026-12-14'
                    t['url'] = 'https://t.pia.jp/pia/event/event.do?eventCd=2690511'
                    n += 1
        if e['id'] == 60992:
            for t in e['tickets']:
                if t.get('startDate') == '2026-12-14':
                    t['soldout'] = True; t['saleEnded'] = True; t['saleEndedSince'] = '2026-12-14'
                    n += 1
    assert n == 2, n
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
    print('直した', n)
finally:
    os.remove(LK)
