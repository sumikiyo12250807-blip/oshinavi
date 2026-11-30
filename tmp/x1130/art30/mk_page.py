# -*- coding: utf-8 -*-
# 11/30 記事3本の確認ページ（本文＋出典URL）→ artcheck_1130.html（x1119/art19/mk_page.py の形）
import io, re
A = 'C:/Users/user/oshinavi/tmp/x1130/art30/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('takechiyo', '桂竹千代真打昇進披露興行 FINAL（12/1 発売）'), ('hanzakiyoshiko', '半﨑美子 明日を拓くコンサート2027（12/3 発売）'), ('shimazuaya', '島津亜矢コンサートツアー2027～新しい道～（12/4 発売）')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴1🟠2🟡7 → 直した。「」の引用は全部ページの文字と一致・曜日と祝日も全部一致',
    '島津亜矢：2/23 丹波篠山の開演はテイチクが 15:30・主催のホールが 15:00＝主催に合わせた／京都観光Navi の紹介は 2026年 9/15 の「40周年記念ツアー〜ありがとう〜」のもの＝ツアー名と日付を本文に入れた／「新しい道」に込めた意味は公式・報道のどこにも無い＝書いていないわ',
    '半﨑美子：石川の2公演は「地球へ」ツアーではなく「10th Anniversary 半﨑美子～明日を拓くコンサート2027～」＝2行目はこの名前／教科書の行は年を外した（経歴の年譜にしない）／「市営」と「今、あなたに届けたい歌がある」（前のツアーの言葉）は外した／沖縄はワンドリンク代600円を書いた',
    '桂竹千代：オールドキッズは「問い合わせ先」で主催とは書かれていない＝「主催の」を外した／開場は売り場 13:00・オールドキッズ 13:30 で食い違う＝開演 14:00 だけ書いた／e+ の出演欄は桂竹丸が抜けている（ぴあ・オールドキッズは6人）',
    '丹波篠山 2/23 はぴあ・e+・楽天のどこにも無い（ホールの窓口と OSHINAVI で扱わない売り場だけ）＝カードは作れない／市川 5/15（同じ「新しい道」）がぴあ・e+ に出ていて OSHINAVI に無い＝登録を足すわ',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>11/30 の記事3本（12/1〜12/4 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1130.html')
assert 'artcheck_1130.html' in s and 'takechiyo' in s and '11/30 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
