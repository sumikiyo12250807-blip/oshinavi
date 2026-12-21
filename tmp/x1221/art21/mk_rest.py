# -*- coding: utf-8 -*-
# 12/21 記事3本：独立FCの頼み書き・確認ページ・公開の道具を、きのうの写しから今日の組に
import io, re
S = 'C:/Users/user/oshinavi/tmp/x1220/art20/'
D = 'C:/Users/user/oshinavi/tmp/x1221/art21/'
rep = [('x1220\\art20', 'x1221\\art21'), ('x1220/art20', 'x1221/art21'), ('12/20 記事3本', '12/21 記事3本'),
       ('1220', '1221'), ('miyama', 'julie'), ('choconne', 'godiego'), ('ishida', 'lynch')]
for f in ('mk_page.py', 'publish3.py'):
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in rep:
        s = s.replace(a, b)
    io.open(D + f, 'w', encoding='utf-8').write(s)
fc = io.open(S + 'fc_brief.md', encoding='utf-8').read()
i = fc.index('## 見るもの'); j = fc.index('## やり方')
look = r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1221\art21\julie.md（沢田研二の 2027 年のツアー・愛知県芸術劇場 大ホール R9年 2/2 の一般発売 12/25(金) 10:00＝e+）
- C:\Users\user\oshinavi\tmp\x1221\art21\godiego.md（ゴダイゴ LINE CUBE SHIBUYA R9年 4/30・先行 12/25(金) 18:00〜＝ぴあ）
- C:\Users\user\oshinavi\tmp\x1221\art21\lynch.md（lynch. の 2027 年のツアー・一般発売 12/26(土) 10:00＝福岡 Zepp Fukuoka R9年 4/11・東京 Zepp Haneda R9年 4/18 など）

'''
fc = fc[:i] + look + fc[j:]
k = fc.index('- 特に見てほしいところ'); m = fc.index('\n', k)
fc = fc[:k] + '- 特に見てほしいところ：ツアー名・公演名（正式名称）・会場名・日程・開場開演・料金・今回の発売日時と締切・会場ごとの売り場の入れ違い・このあとの発売（1/9 大阪・1/15 プリセール・1/16 広島・1/23 一般 など）の日時・バンドの顔ぶれ・中身の文（公式の言葉か・報道を経由した本人の言葉を本人の言葉のように引いていないか）・人名の読み（さわだ けんじ など）の出どころ。' + fc[m:]
for a, b in rep[:3]:
    fc = fc.replace(a, b)
io.open(D + 'fc_brief.md', 'w', encoding='utf-8').write(fc)
for f in ('mk_page.py', 'publish3.py', 'fc_brief.md'):
    s = io.open(D + f, encoding='utf-8').read()
    print(f, re.findall(r'x1220|art20|miyama|choconne|ishida|三山|チョコンヌ|石田|MOGAKI', s))
