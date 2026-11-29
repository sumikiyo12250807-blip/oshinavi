# -*- coding: utf-8 -*-
# 1308 清水ミチコ：ぴあのまとめ b2669297 で「予定枚数終了」の2枠に売り切れの印（鍵の中）
#   一般発売＜１２／２６岩手公演＞・一般発売＜１／２４茨城公演＞＝11/29 16時すぎ ぴあの実ページで確認
# あわせて 7296 と 46130（パンどろぼうひろば さっぽろ）の欄を並べて書き出す（直さない・見るだけ）
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix1308'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
o = io.open('tmp/x1129/fix1308.txt', 'w', encoding='utf-8')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(s)
    want = {'一般発売（岩手 12/26公演）〜12/10 23:59', '一般発売（茨城 R9年 1/24公演）〜1/21 23:59'}
    n = 0
    for e in E:
        if e['id'] == 1308:
            for t in e['tickets']:
                if t.get('type') in want and not t.get('soldout'):
                    t['soldout'] = True; n += 1
                    o.write('印を付けた：%s\n' % t['type'])
        if e['id'] in (7296, 46130):
            d = {k: v for k, v in e.items() if k != 'tickets'}
            o.write('id%s %s\n' % (e['id'], json.dumps(d, ensure_ascii=False)))
    assert n == 2, n
    st, en, _ = C.locate(s)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s[:st] + C.dump(E, True, '\r\n') + s[en:])
finally:
    os.remove(LK)
o.close()
print('ok')
