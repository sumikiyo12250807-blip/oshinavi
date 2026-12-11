# -*- coding: utf-8 -*-
# x1209/art09/publish3.py を 12/10 の3本用に写す（12/11 昼 すちこ「おっけだよ」）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1209/art09/publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1209/art09/', 'tmp/x1210/art10/').replace("b'pickup_1209'", "b'pickup_1210'")
a = s.index('A = [\n'); b = s.index(']\n', a) + 2
s = s[:a] + '''A = [
 ('hamada', '浜田麻里', 'R9年 2/28(日) 18:00 東京・東京ガーデンシアター', '44220'),
 ('nntt', 'カヴァレリア', 'R9年 3/6(土)〜3/16(火) 東京・新国立劇場 オペラパレス（全5公演）', '37803,53851,54075'),
 ('kamigata', '上方漫才協会大賞', 'R9年 1/11(月・祝) 18:00 大阪・なんばグランド花月', '61706'),
]
''' + s[b:]
MSG = ('12/11 昼（commit だけ・夜の push で公開）：すちこ「おっけだよ」＝12/10 の記事3本＝pickup/a/hamada.html（浜田麻里 40 Years and Beyond 東京 R9年 2/28・追加販売 12/12 10:00）・'
       'nntt.html（新国立劇場オペラ カヴァレリア・ルスティカーナ／道化師 R9年 3/6〜3/16・一般 12/12 10:00）・kamigata.html（第十二回 上方漫才協会大賞 R9年 1/11・一般 12/12 10:00）＝独立FC と すちこの直しの文を入れた版')
a = s.index("        '12/9 昼（commit だけ"); b = s.index("\\n'\n", a)
s = s[:a] + "        '" + MSG + s[b:]
s = s.replace('# 12/9 昼 すちこ「3本記事OK」＝記事3本（見取り図寄席・読響 高崎・歌心りえ）', '# 12/11 昼 すちこ「おっけだよ」＝12/10 の記事3本（浜田麻里・新国立劇場オペラ・上方漫才協会大賞）')
assert 'x1209' not in s and 'hamada' in s and '12/9 昼' not in s and 'mitorizu' not in s
io.open('C:/Users/user/oshinavi/tmp/x1210/art10/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
