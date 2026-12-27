# -*- coding: utf-8 -*-
# 12/27 記事3本を載せる道具を 12/26 から写す（🚨すちこの OK のあとに publish3.py を回す）
import io, re, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1226/art26/publish3.py', encoding='utf-8').read()
a = s.index('A = ['); b = s.index(']\n', a) + 2
s = s[:a] + ("A = [\n"
 " ('ikue50th2703', 'ikue50', '榊原郁恵', 'R9年 3/6(土)〜3/14(日) 大阪・新歌舞伎座', '54255,52920'),\n"
 " ('kobayashiakira2703', 'kobayashiakira', '小林旭', 'R9年 3/11(木) 15:00 東京・新宿文化センター 大ホール', '47993,47912'),\n"
 " ('nishiyamakotaro2705', 'nishiyama', '西山宏太朗', 'R9年 5/4(火・祝) 大阪／5/29(土) 東京', '51208'),\n"
 "]\n") + s[b:]
s = s.replace('tmp/x1226/art26/', 'tmp/x1227/art27/').replace('pickup_1226', 'pickup_1227').replace("'tmp/x1226/day'", "'tmp/x1227/day'")
i = s.index("        '12/27（commit"); j = s.index("        'Co-Authored-By")
s = s[:i] + "        '12/27（commit・公開は次の push）：すちこの OK＝記事3本＝榊原郁恵 芸能生活50周年記念公演・小林旭 芸能生活70周年記念コンサート・西山宏太朗 おむすびツアー（独立の確かめを通した版）→ 台帳・一覧・CD/宿ボタン・カードの記事ボタン／描画失敗0\\n\\n'\n" + s[j:]
s = s.replace('# 12/26 すちこの OK のあと', '# 12/27 すちこの OK のあと')
assert 'x1226' not in s and 'ukinedori' not in s
compile(s, 'publish3', 'exec')
io.open('tmp/x1227/art27/publish3.py', 'w', encoding='utf-8').write(s)
for x in ('ikue50th2703', 'kobayashiakira2703', 'nishiyamakotaro2705'):
    print(x, os.path.exists('pickup/a/%s.html' % x))
p = 'plan.md'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
k = 'OK のあと tmp/x1226/art26/mk_publish3.py を写して組みこむ'
assert t.count(k) == 1
t = t.replace(k, '🚨OK をもらったら python -X utf8 tmp/x1227/art27/publish3.py を1回だけ回す（用意済み・まだ回していない）')
i = t.index('- 📖 12/27 10:1x')
t = t[:i] + '- ☀️ 昼の便 tmp/x1227/noon27.py を 10:3x に裏で起こした（13:02 まで自分で待つ → 今日発売の締切 → 13:31 から公開）＝13:37 の目覚ましでもう一度起こさない・noon27.txt を見る。手の直しが済んだら tmp/x1227/fixes27.done を置く（ないと 13:45 まで待つ）' + nl + t[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
