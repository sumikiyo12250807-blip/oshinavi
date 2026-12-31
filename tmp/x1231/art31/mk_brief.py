# -*- coding: utf-8 -*-
# 12/31 記事3本（ジョーカー・ゲームⅣ・THE KEBABS・SHAKALABBITS）の頼み書き・check・独立の確かめの頼み書きを 12/30 から写す
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1230/art30/', R + 'x1231/art31/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    for w in ('x1230', 'art30', 'いきづらい', 'ikizulive', '春畑', 'haruhata', 'bakusho', '爆生'):
        assert w not in s, (n, w)
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1230\\art30', 'x1231\\art31').replace('x1230/art30', 'x1231/art31').replace('12/30 記事3本', '12/31 記事3本').replace('art30', 'art31')
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- どれか1本の中身が')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1231\art31\<slug>.md）
1. jokergame.md ＝「JOKER GAME THE STAGE PROJECT『ジョーカー・ゲームⅣ』」（正式名は公式で確かめる）R9年 2/12〜2/21 天王洲 銀河劇場／2/27・2/28 京都劇場（peek.txt の 67962）。今回の発売＝登録に 1/9 発売とだけある（元は CoRich の表示＝**発売の時刻・受付名・売り場・料金・公演ごとの開演時刻を公式で必ず確かめる**）。作品（原作・どんな話か）・今回の話・出演者と役（全員を漏れなく）を公式で確かめる。もう終わった先行を今買えるように書かない。
2. kebabs.md ＝ THE KEBABS のツアー（ツアー名は公式で確かめる）（peek.txt の 48599・51501・67037・67233）。登録で見えているのは R9年 2/4 愛知 名古屋クラブクアトロ・2/9 東京 EX THEATER ROPPONGI・2/15 大阪 BIGCAT・2/17 宮城 仙台darwin・2/22 福岡 BEAT STATION。今回の発売＝R9年 1/9 10:00 の一般発売（**大阪と宮城の一般発売の日時も公式で確かめる**）。会場を漏れなく（登録にない会場があれば知らせる）・会場ごとの開場開演・料金・ドリンク代・ゲスト。1/12 の 9mm Parabellum Bullet との LIQUIDROOM は登録で先行が終わっている＝今も買えるか確かめて、買える時だけ1行。ツアーの趣旨・本人の言葉・新しい作品との関係を公式で確かめる。
3. shaka.md ＝ SHAKALABBITS のツアー（ツアー名は公式で確かめる）（peek.txt の 49863・69714・71868・73008・73009）。今回の発売＝R9年 1/8 20:00 の一般発売（登録で見えているのは東京 2/14 LIQUIDROOM・京都 3/22・宮城 3/28。**ほかの会場〔群馬・埼玉・横浜・福岡・熊本・苫小牧・札幌・岐阜ほか〕の一般発売の日時を公式で確かめる**）。会場を漏れなく・会場ごとの日・開場開演・料金・ドリンク代・ゲスト（宮城は MAYSON's PARTY らしい＝確かめる・会場ごとに取り違えない）。ツアーの趣旨・本人の言葉・新しい作品との関係を公式で確かめる。🚨活動の年譜（休止・再開・結成）は書かない。Dizzy Sunfist のツアーへの出演（25009）は書かなくてよい。
''' + s[j:]
s = s.replace('「春畑道哉（読みは確かめる）」', '「天王洲 銀河劇場（読みは確かめる）」')
assert '15ページまで' in s
wr('brief.md', s)
c = mv(rd(O + 'check.py')).replace("('ikizulive', 'haruhata', 'bakusho')", "('jokergame', 'kebabs', 'shaka')"); assert "'shaka'" in c; wr('check.py', c)
f = mv(rd(O + 'fc_brief.md')); i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1231\art31\jokergame.md（ジョーカー・ゲームⅣ・銀河劇場と京都劇場・出演者と役・公演日程・料金・発売の時刻と売り場）
- C:\Users\user\oshinavi\tmp\x1231\art31\kebabs.md（THE KEBABS のツアー・会場ごとの日時・料金・受付）
- C:\Users\user\oshinavi\tmp\x1231\art31\shaka.md（SHAKALABBITS のツアー・会場ごとの日時・ゲスト・料金・受付）

''' + f[j:]
f = f.replace('春畑道哉のツアーの会場ごとの日程と、爆生!!お笑いの会場ごとの出演者（取り違え・抜け）', 'THE KEBABS と SHAKALABBITS の会場ごとの日程・ゲスト・一般発売の日時と、ジョーカー・ゲームⅣの出演者と役（取り違え・抜け）')
wr('fc_brief.md', f)
print(s[s.index('## 3本'):][:3500]); print('=====FC====='); print(f[:1500])
