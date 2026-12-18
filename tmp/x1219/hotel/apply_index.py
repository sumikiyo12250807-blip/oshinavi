# -*- coding: utf-8 -*-
# 12/19 すちこ「いいわね　全部それに変えることできる？」＝宿の横長ボタンの文字を
#   「◯◯の近く（黄色）／M月D日のホテルの空き状況を見る」（見本の A）に。会場が1つのカードだけ（今と同じ条件）。
#   絵は文字を消した img/btn_hotel_wide_blank.png・文字は HTML で重ねる。押すと沈むのは今のまま。
# 書き込みは鍵 tmp/x1112/index.lock を取ってから（中でほかの道具は呼ばない）
import os, sys, time, shutil
os.chdir('C:/Users/user/oshinavi')
LOCK = 'tmp/x1112/index.lock'
shutil.copyfile('tmp/x1219/hotel/btn_hotel_wide_blank.png', 'img/btn_hotel_wide_blank.png')

EDITS = [
    (b'.hotel-wide-btn img{width:100%;height:auto;display:block}\r\n',
     b'.hotel-wide-btn img{width:100%;height:auto;display:block}\r\n' +
     '/* 12/19 すちこ「会場の名前と日付をボタンに」＝文字を消した絵に「◯◯の近く／M月D日のホテルの空き状況を見る」を重ねる */\r\n'.encode()+
     b'.hotel-wide-btn.hw-txt{position:relative;container-type:inline-size;text-decoration:none}\r\n'
     b'.hw-txt .hw-t{position:absolute;left:5%;right:27%;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;line-height:1.15;color:#fff;font-weight:900;text-shadow:0 0 2px #0a1232,0 0 2px #0a1232,0 2px 3px rgba(0,0,0,.8);white-space:nowrap}\r\n'
     b'.hw-txt .hw-t span{overflow:hidden;text-overflow:ellipsis}\r\n'
     b'.hw-txt .hw-1{font-size:4.1cqw;color:#ffe46a}.hw-txt .hw-2{font-size:4.6cqw}\r\n'),
    ('        hotelNight = (+ev.date.slice(5, 7)) + "/" + (+ev.date.slice(8, 10));\r\n'.encode(),
     ('        hotelNight = (+ev.date.slice(5, 7)) + "/" + (+ev.date.slice(8, 10));\r\n'
      '        hotelDay = (+ev.date.slice(5, 7)) + "月" + (+ev.date.slice(8, 10)) + "日";   // 12/19 ボタンの文字に出す\r\n').encode()),
    ('    let hotelDest = "", hotelNight = "";'.encode(),
     '    let hotelDest = "", hotelNight = "", hotelDay = "";'.encode()),
    ('<img src="img/btn_hotel_wide.png" alt="会場近くのホテルを探す" width="1000" height="124" loading="lazy" decoding="async"></a></div>`'.encode(),
     ('<img src="img/btn_hotel_wide_blank.png" alt="" width="1000" height="124" loading="lazy" decoding="async">'
      '<span class="hw-t"><span class="hw-1">${hotelDest}の近く</span><span class="hw-2">${hotelDay ? hotelDay + "の" : ""}ホテルの空き状況を見る</span></span></a></div>`').encode()),
    ('<a class="hotel-wide-btn" href="${hotelHref}"'.encode(),
     '<a class="hotel-wide-btn hw-txt" href="${hotelHref}"'.encode()),
]

t0 = time.time()
while True:
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, b'hotel_btn_1219')
        os.close(fd)
        break
    except FileExistsError:
        if time.time() - t0 > 1800:
            print('鍵が30分あかない'); sys.exit(2)
        time.sleep(5)
try:
    b = open('index.html', 'rb').read()
    for old, new in EDITS:
        n = b.count(old)
        if n != 1:
            print('見つからない/2つ以上', n, old[:60].decode('utf-8', 'replace')); sys.exit(1)
        b = b.replace(old, new)
    open('index.html', 'wb').write(b)
    print('直した', len(EDITS), '所')
finally:
    os.remove(LOCK)
