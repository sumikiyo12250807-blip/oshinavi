# -*- coding: utf-8 -*-
# 12/10 記事3本の確認ページ（本文＋出典URL）→ artcheck_1210.html（x1209/art09/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1210/art10/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('hamada', '浜田麻里 40 Years and Beyond 東京 ステージサイド席（R9年 2/28・12/12 発売）'), ('nntt', '新国立劇場オペラ カヴァレリア・ルスティカーナ／道化師（R9年 3/6〜3/16・12/12 一般発売）'), ('kamigata', '第十二回 上方漫才協会大賞（R9年 1/11・12/12 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = ['ファクトチェックで直した所：浜田麻里の「予定枚数に達し次第終了」（出典にない）を外した・「1枚目／2枚目」を出典どおり Disc 7／Disc 8 に・上方漫才協会大賞の第十回の様子を今回の会のことのように書いた3か所を「第十回は」に・中田カウスの読み（確かめられない）を外した・「ですって」2か所を言い切りに',
         '引用は3本とも元のページの文字と一致・曜日は暦で確かめた・禁止の言葉は0']
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/10 の記事3本（12/12 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1210.html')
assert 'artcheck_1210.html' in s and 'hamada' in s and '12/10 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
