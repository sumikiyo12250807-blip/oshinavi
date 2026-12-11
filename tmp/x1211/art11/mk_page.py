# -*- coding: utf-8 -*-
# 12/11 記事3本の確認ページ（本文＋出典URL）→ artcheck_1211.html（x1210/art10/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1211/art11/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('aikawa', '相川七瀬 LIVE 2027 Rock N Roll Journey in 奈良（R9年 2/27・12/12 一般発売）'), ('backhorn', 'THE BACK HORN マニアックヘブンVol.18 名古屋（R9年 2/20・12/12 一般発売）'), ('shota', '春風亭昇太・桂宮治二人会 富山（R9年 3/13・12/14 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = ['ファクトチェックで直した所：相川七瀬のアルバムの売上枚数と武道館の日付（年譜寄り）を外した・「新しい年の旅が奈良から始まる」（2月のビルボードのツアーが先）を外した・たつのに県名（兵庫）を足した／BACK HORN の川崎だけのドリンク・展示の話と「3か所とも12/12 一般発売」（名古屋しか確かめられない）を外した・「1人4枚まで」（購入の条件）を外した・Real Sound の言葉は「これまでのマニヘブでは」と前の回の話だと分かる形に／鏡味味千代の研修と師匠（年譜寄り）を外した',
         '引用は書き手と確かめ係の2人とも元のページの文字と一致・曜日は暦で確かめた・禁止の言葉は0']
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/11 の記事3本（12/12・12/14 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1211.html')
assert 'artcheck_1211.html' in s and 'aikawa' in s and '12/11 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
