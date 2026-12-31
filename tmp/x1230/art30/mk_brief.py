# -*- coding: utf-8 -*-
# 12/30 記事3本（いきづらい部! 3rd LIVE・春畑道哉・爆生!!お笑い）の dump・頼み書き・check・独立の確かめの頼み書きを 12/29 から写す
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1229/art29/', R + 'x1230/art30/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    for w in ('x1229', 'art29', 'フラワーカンパニーズ', 'flowercompanyz', 'lisani', 'arimura', '有村'):
        assert w not in s, (n, w)
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1229\\art29', 'x1230\\art30').replace('x1229/art29', 'x1230/art30').replace('12/29 記事3本', '12/30 記事3本').replace('art29', 'art30')
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'ikizulive': r'イキヅライブ|いきづらい部', 'haruhata': r'春畑道哉', 'bakusho': r'爆生'}" + d[b:]
wr('dump.py', d); exec(compile(d, 'dump', 'exec'))
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- どれか1本の中身が')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1230\art30\<slug>.md）
1. ikizulive.md ＝「イキヅライブ! LOVELIVE! BLUEBIRD いきづらい部! 3rd LIVE ～いつかみんなで叶いそう～」（正式名は公式で確かめる）R9年 3/27・3/28 有明アリーナ／4/10・4/11 GLION ARENA KOBE（peek.txt の 53943）。今回の発売＝登録に兵庫2公演の「追加先行抽選」R9年 1/9 12:00〜1/31 がある（受付名・締切の時刻・抽選か・東京の公演にも受付があるかを公式と売り場で確かめる）。12/6 に終わった受付を今買えるように書かない。作品の説明・ライブの趣旨・出演者（全員を漏れなく・公演ごとに違えば取り違えない）・開場開演・料金を公式で確かめる。
2. haruhata.md ＝春畑道哉のツアー（ツアー名は公式で確かめる）（peek.txt の 42978 と 57590）。今回の発売＝登録に R9年 1/9 10:00 からの一般発売がある（登録で日が見えているのは北海道 2/28 と大阪 2/19 だけ＝ほかの会場〔羽田・横浜・名古屋・福岡〕の日と発売日を公式で確かめる）。会場を漏れなく・会場ごとの日時・料金・ドリンク代。ツアーの趣旨・本人の言葉・新しい作品との関係を公式で確かめる。
3. bakusho.md ＝「爆生!!お笑い」（正式名は公式で確かめる）（peek.txt の 55116・64919 と、同じシリーズの 17228・33589・45804・45805・64920）。今回の発売＝R9年 1/9 10:00 からの一般発売で、4/11 の所沢（11:30 と 15:00 らしい）と 4/11 の川口の2つが登録にある。🚨同じ日に所沢と川口の両方が登録にあるので、本当に両方ともあるのか・どちらかの会場の間違いでないかを主催と売り場で必ず確かめる。5/8 川越の「爆生!!ものまね」も同じ日の発売。会場ごとの出演者を取り違えない・全員を漏れなく。もう売っている 1/17 所沢・2/21 座間・3/7 上尾・3/21 結城も会場ごとに短く。
''' + s[j:]
s = s.replace('「有村竜太朗（読みは確かめる）」', '「春畑道哉（読みは確かめる）」')
s = s.replace('- 売り場を叩くのは1本ずつ・4秒おき（同時に何本も叩かない）。', '- 売り場を叩くのは1本ずつ・4秒おき（同時に何本も叩かない）。別の集めが裏で動いているので、ぴあ・イープラスは記事に要るページだけ（全部で15ページまで）。混み合いの画面や429が出たら、そこでやめて知らせる。')
assert '15ページまで' in s and '春畑道哉（読み' in s
wr('brief.md', s)
c = mv(rd(O + 'check.py')).replace("('flowercompanyz', 'lisani2027', 'arimura')", "('ikizulive', 'haruhata', 'bakusho')"); assert "'bakusho'" in c; wr('check.py', c)
f = mv(rd(O + 'fc_brief.md')); i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1230\art30\ikizulive.md（いきづらい部! 3rd LIVE・有明アリーナと GLION ARENA KOBE・出演者・開場開演・料金・受付）
- C:\Users\user\oshinavi\tmp\x1230\art30\haruhata.md（春畑道哉のツアー・会場ごとの日時・料金・受付）
- C:\Users\user\oshinavi\tmp\x1230\art30\bakusho.md（爆生!!お笑い・会場ごとの日時・出演者・料金・受付。4/11 に所沢と川口の両方があるのが本当か）

''' + f[j:]
f = f.replace('有村竜太朗のツアーの会場ごとの日程とリスアニ!の日ごとの出演者（取り違え・抜け）', '春畑道哉のツアーの会場ごとの日程と、爆生!!お笑いの会場ごとの出演者（取り違え・抜け）')
wr('fc_brief.md', f)
print(s); print('=====FC====='); print(f)
