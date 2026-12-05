# -*- coding: utf-8 -*-
# 12/5 記事3本の確認ページ（本文＋出典URL）→ artcheck_1205.html（x1204/art04/mk_page.py の写し）
import io
A = 'C:/Users/user/oshinavi/tmp/x1205/art05/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('shinkigeki', '新喜劇出前ツアー2026（長崎 R9年 3/22・12/6／石川 3/21・12/7 一般発売）'), ('takagi', '髙木竜馬 ピアノ・リサイタルツアー2027（千葉 R9年 4/4・12/9 一般発売）'), ('sadie', 'Sadie TOUR 2027（岡山 R9年 1/10・広島 1/11・12/6 一般発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴1🟠3🟡7。開場開演・料金・発売と締切・引用・曜日は合っていた',
    '直したところ＝新喜劇：沖縄 R9年 1/17 を外した（FANY で2回とも予定数終了）・「1回の申込みで1公演・10枚まで」を外した（購入の条件）・「いま買える回」を「一般発売が始まっている」に・寛平の願いの引用を外した（ツアーでなくエール・ソングの話だった）',
    '直したところ＝髙木竜馬：経歴の4行（ピアノの森の役・オーケストラとの共演・アルバムの枚数・大学の講師）を外した・「座席を選んで買える」を外した・「ほかの会場も」を「イープラスで売っているほかの会場も」に（兵庫はイープラスで売っていない）／Sadie：Tune のトークゲストを「出たのよ」に（10/23 に済んだ出演）',
    '12/5 夕＝髙木竜馬の締めの1行「浴びてらっしゃい」を「会ってらっしゃい」に（すちこ「浴びてらっしゃいがまた増えて来た」）',
    '書かなかったところ＝Sadie のドリンク代（公式にもイープラスにも書いていない＝確かめられない）',
    '登録の直し＝髙木竜馬 千葉の一般発売に e+ の締切 R9年 4/4 11:00 を入れた（commit 済み）',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>12/5 の記事3本（12/6〜12/9 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1205.html')
assert 'artcheck_1205.html' in s and 'shinkigeki' in s and '12/5 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
