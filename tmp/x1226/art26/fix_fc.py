# -*- coding: utf-8 -*-
# 独立の確かめ（fc.md）の🟠2・🟡を直す ＋ 分ける道具の公演名を売り場の表記に ＋ 確認ページの「見てほしいところ」
import io
D = 'C:/Users/user/oshinavi/tmp/x1226/art26/'
def fix(f, prs):
    s = io.open(f, encoding='utf-8').read()
    for a, b in prs:
        assert s.count(a) == 1, (f, a)
        s = s.replace(a, b)
    io.open(f, 'w', encoding='utf-8').write(s)
fix(D + 'grandprincess.md', [
    ('Ladies Seatは2,000円で、いちばん手ごろだわ。', 'Ladies Seatは2,000円だわ。\n㊟Ladies Seatは、昨年の大会では女性限定の席だったの。買う前に売り場で確かめてね。'),
    ('当日券は、どの席も前売りより500円高くなるのよ。', '当日券は、この6種類とも前売りより500円高くなるのよ。'),
    ('「「芽が出て育っていく」というイメージに加え「スズメバチみたいに強く」という意味もある。」', '『「芽が出て育っていく」というイメージに加え「スズメバチみたいに強く」という意味もある。』'),
])
fix(D + 'ayame18.md', [('視聴券は3,000円なの。', '視聴券は3,000円なの。\n配信の売り出しの日は、決まり次第公式サイトでお知らせされるわ。')])
fix(D + 'festvainqueur.md', [
    ('年内には、12/28(月)に高田馬場CLUB PHASEで『暴れ納め』も2公演あるの。\nイープラスの受付は、16:00の回が15:45まで、19:00の回が18:45までよ。\n', ''),
    ('新章の幕開けの一曲のあとに来るツアーの名前が、越えていくという意味の英語の『BEYOND』。\n曲を聴き込んでから行くと、ツアーの名前がぐっと近くなるわ。\n', 'その新章の一曲のあとにやって来るのが、1月のツアー『BEYOND』なのね。\n'),
])
s = io.open(D + 'sources.md', encoding='utf-8').read()
i = s.index('- 12/28『暴れ納め』16:00'); s = s[:i].rstrip() + '\n'
s = s.replace('\n## ayame18', '- Ladies Seat が昨年9月の大会では女性限定 →\nhttps://www.tjpw.jp/news/6857cda2f9e96a0002487865\n\n## ayame18', 1)
io.open(D + 'sources.md', 'w', encoding='utf-8').write(s)
io.open(D + 'notes.txt', 'w', encoding='utf-8').write('''書いた係とは別の係が、公式と売り場のページを開き直して確かめた＝大きなまちがい0件。日時・会場・料金・出演者・発売日時・引用は全部合っていた
東京女子プロレス：Ladies Seat は昨年の大会で女性限定だった。今回もそうかは公式に書いていないので、「売り場で確かめてね」と添えた
東京女子プロレス：対戦カードは公式の大会ページにまだない。記事は選手の紹介が中心
あやめ十八番：3/8 の映像配信は、売り出しの日がまだ決まっていない。そのことも書いた
FEST VAINQUEUR：12/30 に発売になるのは、3組のライブではなくワンマン8公演。記事はワンマンの内容で書いた
FEST VAINQUEUR：料金が確かめられたのは東京・高田馬場の2公演だけ。ほかの会場は「売り場で確かめてね」と書いた
''')
fix('C:/Users/user/oshinavi/tmp/x1226/fest_split.py', [("'FEST VAINQUEUR『暴れ納め』'", "'FEST VAINQUEUR 2026 LIVE 『暴れ納め』'")])
print('ok')
