# -*- coding: utf-8 -*-
# 12/23 すちこ「おｋ」＝記事3本（福山蒼井・寛平GM 新喜劇出前ツアー 神奈川・岩手・ダブルヒガシ）＝x1222 の publish3.py を写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1222/art22/publish3.py', encoding='utf-8').read()
a = s.index('A = [')
b = s.index(']\n', a) + 2
A = ("A = [\n"
     " ('fukuyamaaoi2701', 'fukuyamaaoi', '福山蒼井', 'R9年 1/16(土) 14:00 ／ 17:00 東京・時事通信ホール', '42983'),\n"
     " ('kanpei2703', 'kanpei', '新喜劇出前ツアー', 'R9年 3/27(土) 11:00 ／ 14:30 神奈川・相模原市民会館 ホール ／ 3/28(日) 10:30 ／ 14:00 岩手・トーサイクラシックホール岩手（岩手県民会館）大ホール', '67091,67092,70162,70163'),\n"
     " ('doublehigashi2701', 'doublehigashi', 'ダブルヒガシ', 'R9年 1/27(水) 19:00 東京・IMM THEATER', '67077'),\n"
     "]\n")
s = s[:a] + A + s[b:]
s = s.replace("D0 = 'tmp/x1222/art22/'", "D0 = 'tmp/x1223/art23/'").replace("'pickup_1222'", "'pickup_1223'").replace("'tmp/x1222/spot'", "'tmp/x1223/day'")
i = s.index("        '12/22（commit")
j = s.index("        'Co-Authored-By")
s = s[:i] + ("        '12/23（commit・明日の昼の push で公開）：すちこ「おｋ」＝記事3本＝pickup/a/fukuyamaaoi2701.html（福山蒼井トークショー2027春 一般 12/28 10:00）・kanpei2703.html（寛平GMプロデュース公演 新喜劇出前ツアー2026 神奈川・岩手 一般 12/26 10:00）・doublehigashi2701.html（短期集中！ダブルヒガシのダイエットシアターAGAIN 一般 12/26 10:00）＝独立FC 🔴0🟠2 を直した版\\n'\n"
             "        '→ 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／描画失敗0。記事の FC で見つけた 42983 の出演（江口拓也 夜の部のみ）と締切の時刻も同じ commit\\n\\n'\n") + s[j:]
s = s.replace('session_01FQDm48AGG9mtoS4tsThhw1', 'session_01FQDm4BYSMN7nd7NWgPZksK').replace('12/22 すちこ「3本OK」', '12/23 すちこ「おｋ」')
assert 'x1222' not in s and 'teranaka' not in s
io.open('C:/Users/user/oshinavi/tmp/x1223/art23/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
