# -*- coding: utf-8 -*-
# 12/26 記事3本を載せる道具を 12/25 から写す（すちこの OK のあとに publish3.py を回す・FC で日時や会場が動いたら A を直す）
import io, re
s = io.open('C:/Users/user/oshinavi/tmp/x1225/art25/publish3.py', encoding='utf-8').read()
a = s.index('A = ['); b = s.index(']\n', a) + 2
s = s[:a] + ("A = [\n"
 " ('grandprincess27', 'grandprincess', 'GRAND PRINCESS', 'R9年 3/21(日) 14:00 東京・EBARA WAVEアリーナおおた', '71246'),\n"
 " ('ukinedori2703', 'ayame18', 'あやめ十八番', 'R9年 3/4(木)〜3/9(火) 東京・座・高円寺１', '64888'),\n"
 " ('festvainqueur2701', 'festvainqueur', 'FEST VAINQUEUR', 'R9年 1/9(土)〜2/23(火) 大阪・東京・愛知', '37693'),\n"
 "]\n") + s[b:]
s = s.replace('tmp/x1225/art25/', 'tmp/x1226/art26/').replace('pickup_1225', 'pickup_1226').replace("'tmp/x1225/day'", "'tmp/x1226/day'")
i = s.index("        '12/25（commit"); j = s.index("        'Co-Authored-By")
s = s[:i] + "        '12/26（commit・公開は次の push）：すちこの OK＝記事3本＝GRAND PRINCESS 27・あやめ十八番 浮寝鳥・FEST VAINQUEUR ワンマン（BEYOND・暴レンタイン2027）（独立の確かめを通した版）→ 台帳・一覧・CD/宿ボタン・カードの記事ボタン／描画失敗0\\n\\n'\n" + s[j:]
s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi', s)
s = s.replace('# 12/25 すちこ「ok」', '# 12/26 すちこの OK のあと')
assert 'x1225' not in s and 'asakura' not in s
compile(s, 'publish3', 'exec')
io.open('C:/Users/user/oshinavi/tmp/x1226/art26/publish3.py', 'w', encoding='utf-8').write(s)
import datetime
print([(d, '月火水木金土日'[datetime.date(2027, *d).weekday()]) for d in ((1, 9), (2, 23), (3, 4), (3, 9), (3, 21))])
