# -*- coding: utf-8 -*-
# 12/4 昼 すちこ「3本はおっけー👌」＝tmp/x1203/art03/publish3.py を今日の3本（T.M.Revolution・荻野目洋子・シエナ）に写して回す
import io, subprocess, sys
s = io.open('C:/Users/user/oshinavi/tmp/x1203/art03/publish3.py', encoding='utf-8').read()
s = s.replace('12/3 夜 すちこ「オッケー」＝記事3本（しずる・木村家・ソッリマ）', '12/4 昼 すちこ「3本はおっけー👌」＝記事3本（T.M.Revolution・荻野目洋子・シエナ）')
s = s.replace("D0 = 'tmp/x1203/art03/'", "D0 = 'tmp/x1204/art04/'")
a = s.index('A = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''A = [
 ('tmr', 'T.M.Revolution', 'R9年 1/16(土) 18:00 石川・金沢歌劇座 他', '48003'),
 ('oginome', '荻野目洋子', 'R9年 3/20(土) 17:00 埼玉・あげお富士住建ホール 大ホール 他', '48009'),
 ('siena', 'シエナ', 'R9年 5/1(土) 14:00 東京・文京シビックホール 他', '55138'),
]
''' + s[b:]
s = s.replace("b'pickup_1203'", "b'pickup_1204'")
a = s.index("'12/3 夜（commit"); b = s.index("'→ 台帳", a)
s = s[:a] + ("'12/4 昼（commit だけ・夜の push で公開）：すちこ「3本はおっけー👌」＝記事3本＝"
             "pickup/a/tmr.html（T.M.Revolution REWIND OF CLOUD NINE／Joker Type 2 金沢 R9年 1/16・1/17・一般 12/5 10:00）・"
             "oginome.html（荻野目洋子 Jukebox of Memories 2027 上尾 R9年 3/20・一般 12/6 10:00）・"
             "siena.html（シエナ・ウインド・オーケストラ MUSIC LETTER CONCERT 2027 東京・神戸・愛知 R9年 5月・一般 12/5 10:00）\\n'\n        ") + s[b:]
assert 'shizuru' not in s and 'x1203' not in s and 'しずる' not in s
io.open('C:/Users/user/oshinavi/tmp/x1204/art04/publish3.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/x1204/art04/publish3.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-800:])
