# -*- coding: utf-8 -*-
# 12/28 記事3本の dump・頼み書き・check・独立チェックの頼み書きを 12/27 から写す
import io, re
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1227/art27/', R + 'x1228/art28/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    for w in ('x1227', 'art27', '榊原', '小林旭', '西山宏太朗', '湖月'):
        assert w not in s, (n, w)
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1227\\art27', 'x1228\\art28').replace('x1227/art27', 'x1228/art28').replace('12/27 記事3本', '12/28 記事3本').replace('art27', 'art28')
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'londonway': r'London Way', 'humbert': r'ハンバート ?ハンバート', 'm1tour': r'M-1グランプリ2026 スペシャルツアー'}" + d[b:]
wr('dump.py', d)
exec(compile(d, 'dump', 'exec'))
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- 読み違えそうな')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1228\art28\<slug>.md）
1. londonway.md ＝宝塚歌劇 宙組公演 ミュージカル・タペストリー『The London Way』／アヴァンチュール・ショー『Ivresse Vague』（正式名は宝塚歌劇の公式で確かめる）（peek.txt の 36750）。兵庫・宝塚大劇場と東京公演。今回の発売＝登録では、東京 R9年 4/11・5/8 公演のプレリザーブ（SS席・S席のセンターブロック限定）1/6 11:00〜1/18 と、兵庫 R9年 3/11 公演の一般発売 1/9 10:00。🚨これは売り場（ぴあ）が扱う特定の日の公演＝宝塚歌劇の公式の前売りの日程とは別なので、どの公演日・どの受付の話かを取り違えない・劇団の一般前売日も公式で確かめて分けて書く。物語・ショーの中身・主な配役・公演期間・料金を公式で確かめる。
2. humbert.md ＝ハンバートハンバートの R9年のホールツアー（ツアー名は公式で確かめる）2/14〜5/30（peek.txt の 45970・42970・34292・34293 ほか）。今回の発売＝北海道 R9年 4/10 公演の2次プレリザーブ 1/5 12:00〜1/17、一般発売 1/23 10:00（北海道・福岡・熊本。ほかの会場の一般の日も公式で確かめる）、いま受付中の先行は短く（抽選と先着を取り違えない）。ツアーの趣旨・本人の言葉・新しい作品との関係・会場ごとの日時・料金を公式で確かめる。
3. m1tour.md ＝「M-1グランプリ2026 スペシャルツアー」（正式名は公式で確かめる）R9年 2/14〜5/19 全国（peek.txt の 73080〜73147・72918・73601）。今回の発売＝一般発売 R9年 1/9 10:00。会場ごとの日程（宮城 5/19 東京エレクトロンホール宮城を含む）・1日に何公演か・出演予定・料金を公式と FANY で確かめる。日程は表でなく文で、地方ごとに読みやすくまとめる（全部の会場を漏れなく・登録と公式を突き合わせる）。出演者は公演ごとに違う＝「どの会場にも全員が出る」と読める書き方をしない。M-1 の結果や順位は書かない。
- どれか1本の中身が公式でほとんど見つからない時は、無理に膨らませず、その旨を最後の返答で知らせる（推測で埋めない）。
''' + s[j:]
s = re.sub(r'「小林旭（読みは確かめる）」「湖月わたる（読みは確かめる）」「西山宏太朗（読みは確かめる）」', '「桜木みなと（読みは確かめる）」「春乃さくら（読みは確かめる）」', s)
wr('brief.md', s)
c = mv(rd(O + 'check.py')).replace("('ikue50', 'kobayashiakira', 'nishiyama')", "('londonway', 'humbert', 'm1tour')")
assert "'londonway'" in c
wr('check.py', c)
f = mv(rd(O + 'fc_brief.md'))
i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1228\art28\londonway.md（宝塚歌劇 宙組『The London Way』『Ivresse Vague』・宝塚大劇場と東京・公演期間・配役・料金・ぴあの扱う公演日 R9年 3/11・4/11・5/8 と受付の日時・劇団の前売りの日との区別）
- C:\Users\user\oshinavi\tmp\x1228\art28\humbert.md（ハンバートハンバートのホールツアー R9年 2/14〜5/30・会場ごとの日程・受付ごとの日時と抽選／先着・料金）
- C:\Users\user\oshinavi\tmp\x1228\art28\m1tour.md（M-1グランプリ2026 スペシャルツアー・全会場の日程と公演数・一般発売 1/9 10:00・料金・出演予定）

''' + f[j:]
f = f.replace('榊原郁恵の東京と大阪の日程・西山宏太朗の会場ごとの日程（取り違え・抜け）', 'ハンバートハンバートと M-1 ツアーの会場ごとの日程（取り違え・抜け）')
wr('fc_brief.md', f)
p = 'C:/Users/user/oshinavi/plan.md'
t = io.open(p, encoding='utf-8', newline='').read()
k = '- ✅ 12/28 Gemini の日替わり'; assert t.count(k) == 1
nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace(k, '- 📖 12/28 今日の記事3本＝宝塚宙組『The London Way』（londonway）・ハンバートハンバート（humbert）・M-1グランプリ2026 スペシャルツアー（m1tour）＝tmp/x1228/art28（書き手の係が動作中・もう一度出さない）▶ 独立の確かめ（fc_brief.md）→ 直し → 本文を全文チャットへ・確認ページ・PushNotification → すちこの OK → 組みこみ' + nl + k)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
