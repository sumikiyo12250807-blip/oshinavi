# -*- coding: utf-8 -*-
# 12/25 すちこ「ok」＝記事3本＝x1224 の publish3.py を写す
import io, re
s = io.open('C:/Users/user/oshinavi/tmp/x1224/art24/publish3.py', encoding='utf-8').read()
a = s.index('A = ['); b = s.index(']\n', a) + 2
s = s[:a] + ("A = [\n"
 " ('asakuramomo2705', 'asakuramomo', '麻倉もも', 'R9年 5/1(土) 14:30 千葉・千葉県文化会館 大ホール', '61363'),\n"
 " ('dondecolte2704', 'dondecolte', 'ドンデコルテ', 'R9年 4/30(金) 18:30 宮城・日立システムズホール仙台 シアターホール ／ 6/19(土) 15:00 沖縄・琉球新報ホール ／ 8/14(土) 15:00 山口・スターピアくだまつ 大ホール', '71691,71572'),\n"
 " ('kimiuso2704', 'kimiuso', '四月は君の嘘', 'R9年 4/30(金) 19:00 東京・浜離宮朝日ホール', '55480'),\n"
 "]\n") + s[b:]
s = s.replace("D0 = 'tmp/x1224/art24/'", "D0 = 'tmp/x1225/art25/'").replace("'pickup_1224'", "'pickup_1225'").replace("'tmp/x1224/day'", "'tmp/x1225/day'")
i = s.index("        '12/24（commit"); j = s.index("        'Co-Authored-By")
s = s[:i] + ("        '12/25（commit・昼の push で公開）：すちこ「ok」＝記事3本＝pickup/a/asakuramomo2705.html（PREMIUM SYMPHONIC CONCERT 千葉 一般 12/26 10:00）・dondecolte2704.html（まん才日本どんでばなし 宮城・沖縄・山口 一般 12/30 10:00）・kimiuso2704.html（四月は君の嘘コンサート 一般 1/4 12:00）＝独立FC 🔴0🟠1 を直した版\\n'\n"
 "        '→ 台帳・一覧・CD/宿ボタン・カードの記事ボタン／麻倉もも 千葉の枠をツアー 45255 から 61363 へ移した・東京 2/21 の一般（予定枚数終了）を足した／描画失敗0\\n\\n'\n") + s[j:]
s = s.replace('Claude Opus 5.5 <', 'Claude Opus 5.6 <')
s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg', s)
s = s.replace('12/24 すちこ「3本の記事おっけーよ」＝記事3本（寺中友将・漫才のDENDO・MORISAKI WIN CLASSICS）', '12/25 すちこ「ok」＝記事3本')
assert 'x1224' not in s and 'asaikenichi' not in s
io.open('C:/Users/user/oshinavi/tmp/x1225/art25/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
