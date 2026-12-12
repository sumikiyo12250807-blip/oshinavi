# -*- coding: utf-8 -*-
# 12/12 記事3本の確認ページ（本文＋出典URL）→ artcheck_1212.html（x1211/art11/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1212/art12/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('odawara', 'よしもとお笑いライブin小田原2027（R9年 2/12・12/13 一般発売）'), ('harada', '原田真二 50th Anniversary Live Tour 大久保（R9年 3/13・12/16 一般発売）'), ('fuyumi', '坂本冬美 埼玉・北海道（R9年 3/18・4/22〜4/25・12/16・12/17 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
NOTES = ['ファクトチェックで直した所：坂本冬美の見出しのツアー名（長い名前は福井・大阪の売り場の名前で、今回の埼玉・北海道は「坂本冬美」だけ）を売り場どおりに・「40周年記念コンサート」の呼び名（1月の会場だけ）を外した・明治座の「締めくくり」を外した（記事の公演は明治座より後）・埼玉にぴあを足した・北海道のイープラス（販売日未定）を外した／小田原の「当日5,000円」（売り場に無い）・「主催・企画・制作は吉本興業」（裏が取れない）・「10枚まで」（購入の条件）を外した・締切を 2/11(木・祝) に・「鉄道好き」を「鉄道ネタでもおなじみ」に／原田真二の「５０周年バンドコンサート」は成城公演の告知だと分かる形に',
         '引用は書き手と確かめ係の2人とも元のページの文字と一致・曜日は暦で確かめた・禁止の言葉は0']
s = s[:a] + 'NOTES = %r\n' % NOTES + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/12 の記事3本（12/13・12/16・12/17 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1212.html')
assert 'artcheck_1212.html' in s and 'odawara' in s and '12/12 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
