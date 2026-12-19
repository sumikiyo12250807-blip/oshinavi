# -*- coding: utf-8 -*-
# 12/19 すちこ「キボリノコンノ展　ここの近くのホテルがないみたいだよ」
#   宿のボタンの行き先が「出島メッセ長崎 イベント・展示ホールB」で Expedia の検索が0件（実ブラウザで確かめた）
#   「出島メッセ長崎」だけなら長崎の宿が82軒出た → 会場名の最後のかたまりが日本語の部屋の名前（〜ホール・〜劇場・展示・会議室…）なら、検索の言葉からだけ外す
#   ボタンに出す会場の名前（hotelDest）はそのまま（鍵の中で書く・CRLF を保つ）
import io, os
R = 'C:/Users/user/oshinavi/'
LOCK = R + 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'fix_hotel_room'); os.close(fd)
try:
    raw = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    old = '      hotelDest = dest;\r\n      const pref = String(ev.prefecture || "").trim();'
    new = ('      hotelDest = dest;\r\n'
           '      // 🆕12/19 すちこ「キボリノコンノ展　ここの近くのホテルがないみたいだよ」＝「出島メッセ長崎 イベント・展示ホールB」で宿の検索が0件・「出島メッセ長崎」なら82軒＝最後のかたまりが部屋の名前なら検索の言葉からだけ外す（ボタンの文字はそのまま）\r\n'
           '      const _room = dest.match(/^(.{2,}?)[ \\u3000]+([^ \\u3000]*[\\u3040-\\u30ff\\u4e00-\\u9fff][^ \\u3000]*(?:ホール|劇場|展示|会議室|楽屋|の間|ルーム|ギャラリー|スタジオ|アリーナ)[A-Za-zＡ-Ｚａ-ｚ0-9０-９]?)$/);\r\n'
           '      if (_room) dest = _room[1].trim();\r\n'
           '      const pref = String(ev.prefecture || "").trim();')
    assert raw.count(old) == 1, raw.count(old)
    raw = raw.replace(old, new)
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(raw)
    print('書いた')
finally:
    os.remove(LOCK)
