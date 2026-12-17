# -*- coding: utf-8 -*-
# 12/16 公開の道具 publish3.py を今日の3本に
import io, re
p = 'C:/Users/user/oshinavi/tmp/x1216/art16/publish3.py'
s = io.open(p, encoding='utf-8').read()
a = s.index(" ('orange'"); b = s.index("'55018'),") + len("'55018'),")
s = s[:a] + (" ('fuufu', '夫婦漫才', 'R9年 4/2(金) 13:00 東京・THEATRE1010 ほか全9都市', '26980,52360,52422,58989,66978'),\n"
             " ('oshio', '押尾コータロー', 'R9年 3/22(月・祝) 17:00 愛知・アマノ芸術創造センター名古屋 ほか全10公演', '25268,39366,42998,45926,61326,61884,36211,38688'),\n"
             " ('tgk', '東京グランド花月', 'R9年 2/16(火) 15:00 東京・IMM THEATER ほか全14公演', '61737,61738,61739,61740,61741,61742,61743,61744,61745,61746,61747,61748,61749,61750,62021,64155'),") + s[b:]
s = s.replace("b'pickup_1215'", "b'pickup_1216'")
a = s.index("'12/15（commit だけ"); b = s.index("\\n'", a) + 3
s = s[:a] + "'12/16（commit だけ・夜 19:45 の push で公開）：すちこ OK＝記事3本＝pickup/a/fuufu.html（大地真央・中村梅雀『夫婦漫才』9都市・ファミリーマート先行 12/18 10:00）・oshio.html（押尾コータロー 25th Anniversary Live Tour 10公演・北海道の先行 12/19 10:00・一般 R9年 1/16）・tgk.html（東京グランド花月 R9年 2/16〜2/21 IMM THEATER 14公演・一般 12/19 10:00）＝独立FC 🔴0🟠2🟡8 を直した版\\n'" + s[b:]
assert 'orange' not in s and 'ulfuls' not in s and 'tgk' in s
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
