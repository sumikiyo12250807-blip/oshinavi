# -*- coding: utf-8 -*-
# x1207/art07/publish3.py を 12/9 の3本用に写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1207/art07/publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1207/art07/', 'tmp/x1209/art09/').replace("b'pickup_1207'", "b'pickup_1209'")
a = s.index('A = [\n'); b = s.index(']\n', a) + 2
s = s[:a] + '''A = [
 ('mitorizu', '見取り図寄席', 'R9年 1/10(日) 18:00 長崎・長崎市民会館 文化ホール', '62097'),
 ('yomikyo', '服部百音', 'R9年 3/25(木) 18:30 群馬・高崎芸術劇場 大劇場', '54933'),
 ('utagokoro', '歌心りえ', 'R9年 2/13(土) 14:00 愛知・御園座／R9年 4/24(土) 13:45 埼玉・RaiBoC Hall（さいたま市民会館おおみや）大ホール', '45417,54908,55307'),
]
''' + s[b:]
a = s.index("        '12/7 昼（commit だけ"); b = s.index("\\n'\n", a)
s = s[:a] + "        '12/9 昼（commit だけ・夜の push で公開）：すちこ「3本記事OK」＝記事3本＝pickup/a/mitorizu.html（見取り図寄席in長崎 R9年 1/10・一般 12/13 10:00）・yomikyo.html（読響 高崎公演 広上淳一×服部百音 R9年 3/25・一般 12/11 10:00）・utagokoro.html（歌心りえ Sing Out Loud 御園座 R9年 2/13・一般 12/10 10:00／埼玉 R9年 4/24・一般 12/11 10:00）＝独立FC 🔴1🟠1🟡4 を直した版" + s[b:]
s = s.replace('session_01FQDm4CY8WnxaZo79rz8ENW', 'session_01FQDm48KJEd5Ez9uEb73YBD')
s = s.replace('# 12/7 昼 すちこ「3本の記事はおっけーよ」＝記事3本（舟木一夫・中川晃教・Achaco）', '# 12/9 昼 すちこ「3本記事OK」＝記事3本（見取り図寄席・読響 高崎・歌心りえ）')
assert 'x1207' not in s and 'mitorizu' in s and '12/7 昼' not in s
io.open('C:/Users/user/oshinavi/tmp/x1209/art09/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
