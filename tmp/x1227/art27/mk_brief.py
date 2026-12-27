# -*- coding: utf-8 -*-
# 12/27 記事3本の dump・頼み書き・check・独立チェックの頼み書きを 12/26 から写す
import io, re
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1226/art26/', R + 'x1227/art27/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    assert 'x1226' not in s and '浮寝鳥' not in s and 'VAINQUEUR' not in s, n
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1226\\art26', 'x1227\\art27').replace('x1226/art26', 'x1227/art27').replace('12/26 記事3本', '12/27 記事3本').replace('art26', 'art27')
KEYS = "KEYS = {'ikue50': r'榊原郁恵', 'kobayashiakira': r'小林旭', 'nishiyama': r'西山宏太朗'}"
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + KEYS + d[b:]
wr('dump.py', d)
exec(compile(d, 'dump', 'exec'))
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- 読み違えそうな')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1227\art27\<slug>.md）
1. ikue50.md ＝榊原郁恵 芸能生活50周年記念公演（第一部『大江戸☆ピーターパン』・第二部のショー。正式名は劇場の公式で確かめる）（peek.txt の 54255）。東京・明治座と大阪・新歌舞伎座。今回の発売＝R9年 1/7 発売の枠（どの劇場・どの受付か、時刻・締切を劇場の公式と売り場で確かめる）。物語・見どころ・二部構成の中身・出演・日程・料金を公式で確かめる。芸能生活50周年は公演名として書いてよい（年譜は書かない）。
2. kobayashiakira.md ＝小林旭 芸能生活70周年記念コンサート（正式名は公式・主催で確かめる）R9年 3/11・東京 新宿文化センター 大ホール（peek.txt の 47993）。今回の発売＝R9年 1/8 発売の枠（時刻・締切・受付先を売り場と主催で確かめる）。コンサートの中身（公式の言葉・歌う曲や企画・本人の言葉）・開場開演・料金。本人の近況は公式で確かめられたことだけ。年譜は書かない。
3. nishiyama.md ＝声優・西山宏太朗「KOUTARO NISHIYAMA LIVE TOUR 2027」（正式名は公式で確かめる）R9年 5/4〜5/29（peek.txt の 51208）。今回の発売＝R9年 1/9 発売の枠（どの会場か・時刻・締切を公式と売り場で確かめる）。ツアーの趣旨・本人の言葉・アルバムとの関係・会場ごとの日時・料金・ドリンク代を公式で確かめる。ほかの先行がいま受付中なら短く。
- どれか1本の中身が公式でほとんど見つからない時は、peek.txt に無くてもよいので無理に膨らませず、その旨を最後の返答で知らせる（推測で埋めない）。
''' + s[j:]
s = re.sub(r'「浮寝鳥（読みは確かめる）」「荒井優希（読みは確かめる）」', '「小林旭（読みは確かめる）」「湖月わたる（読みは確かめる）」「西山宏太朗（読みは確かめる）」', s)
wr('brief.md', s)
c = mv(rd(O + 'check.py')).replace("('grandprincess', 'ayame18', 'festvainqueur')", "('ikue50', 'kobayashiakira', 'nishiyama')")
assert "'ikue50'" in c
wr('check.py', c)
f = mv(rd(O + 'fc_brief.md')).replace('# 12/26', '# 12/27')
i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1227\art27\ikue50.md（榊原郁恵 芸能生活50周年記念公演・明治座と新歌舞伎座・R9年 1/7 発売の枠・出演・日程・料金・二部構成の中身）
- C:\Users\user\oshinavi\tmp\x1227\art27\kobayashiakira.md（小林旭 芸能生活70周年記念コンサート・新宿文化センター R9年 3/11・1/8 発売・料金・中身）
- C:\Users\user\oshinavi\tmp\x1227\art27\nishiyama.md（西山宏太朗 LIVE TOUR 2027・R9年 5/4〜5/29・1/9 発売・会場ごとの日程・料金）

''' + f[j:]
f = f.replace('FEST VAINQUEUR の公演ごとの企画名・会場・日程（取り違え・抜け）', '榊原郁恵の東京と大阪の日程・西山宏太朗の会場ごとの日程（取り違え・抜け）')
wr('fc_brief.md', f)
print(rd(N + 'peek.txt'))
