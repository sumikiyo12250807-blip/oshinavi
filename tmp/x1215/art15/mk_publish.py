# -*- coding: utf-8 -*-
# 12/15 すちこ「オッケーよ」＝記事3本の公開の道具（publish3.py の組・id・文を今日の3本に）
import io
p = 'C:/Users/user/oshinavi/tmp/x1215/art15/publish3.py'
s = io.open(p, encoding='utf-8').read()
a = s.index('A = ['); b = s.index(']\n', a) + 2
A = '''A = [
 ('orange', 'ORANGE RANGE', 'R9年 2/5(金) 18:30 長崎・諫早文化会館 大ホール ほか全10公演', '21,55655,67200'),
 ('ulfuls', 'ウルフルズ', 'R9年 2/10(水) 18:30 京都・文化パルク城陽 プラムホール ほか全11公演', '5043,39381,51492'),
 ('sanninbanashi', '三人噺', 'R9年 3/31(水) 17:00 大阪・SkyシアターMBS', '55018'),
]
'''
s = s[:a] + A + s[b:]
s = s.replace("b'pickup_1212'", "b'pickup_1215'")
a = s.index("'12/12 昼（commit だけ"); b = s.index("'Co-Authored-By")
s = s[:a] + ("'12/15（commit だけ・夜 19:45 の push で公開）：すちこ「オッケーよ」＝記事3本＝pickup/a/orange.html（ORANGE RANGE 25周年ホールツアー 10公演・一般 12/19 10:00）・ulfuls.html（ウルフルズ ツーツーウラウラツー シーズン3 11公演・一般 12/19 10:00）・sanninbanashi.html（春蝶・吉弥と一之輔 三人噺 2027 R9年 3/31・一般 12/19 10:00）＝独立FC 🔴1🟠2🟡7 を直した版\\n'\n"
             "        '→ 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／描画失敗0\\n\\n'\n        ") + s[b:]
s = s.replace('session_01FQDm48KJEd5Ez9uEb73YBD', 'session_01FQDm4AFCysuLxkvmeZubGp')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
