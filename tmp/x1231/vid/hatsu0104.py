# -*- coding: utf-8 -*-
# 12/31 朝 すちこ「初詣がいいわ…神様が出て来てハプニング…みんな大吉…大吉oshinavi.jp」＝1/4 お笑いのお話を差しかえる
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1231/vid/'
s = io.open(D + 'lyrics0104.py', encoding='utf-8').read()
for a, b in (
    ('だるまさんが ころんだら とまらなくなって まちじゅうを ころがってったの', 'はつもうでに いったら かみさまが でてきて おおきな くしゃみを したの'),
    ('さかの したで ぶんちゃんと ららちゃんが ざぶとん かかえて まってたわ', 'とんでった おみくじ みんなで つかまえたら みんな だいきち だったわ'),
    ('おしなび どっと じぇーぴー なのよ', 'だいきち おしなび どっと じぇーぴー なのよ')):
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
with io.open(D + 'lyrics0104.py', 'w', encoding='utf-8') as f: f.write(s)
p = subprocess.run([sys.executable, '-X', 'utf8', D + 'lyrics0104.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(p.returncode, p.stderr[-500:])
print(io.open(D + 'suno_owarai_0104j.txt', encoding='utf-8').read())
print(io.open(D + 'lyrics0104_check.txt', encoding='utf-8').read()[-40:])
story = '''# 1/4 発売のまとめ2本のお話（12/31 朝 すちこ OK）
## お笑い「みんな大吉の初詣」＝すちこの案（初詣・神様が出てきてハプニング・みんなでおみくじ・みんな大吉・「大吉oshinavi.jp」）
筋（ハプニングの中身はあたしが足した）＝①ねえさん・ぶんちゃん・ララちゃんが初詣 → ②お賽銭を入れて鈴を鳴らす → ③けむりの中から神様がぽん → ④神様が大きなくしゃみ → ⑤おみくじが箱ごと空へ飛ぶ → ⑥みんなで追いかけてつかまえる → ⑦せーので開く → ⑧みんな大吉（神様も）→ ⑨大吉 oshinavi.jp
人＝ねえさん（赤と金の着物）・ぶんちゃん（キジ白）・ララちゃん（三毛）・白いひげのまるい神様／場所＝雪の朝の神社
## J-POP・アイドル「窓にかいた星」＝「その案でいくわ」
人＝ねえさん（夜空の紺のドレス・星の髪かざり）・ぶんちゃん・ララちゃん・小さな星たち
'''
with io.open(D + 'story0104.md', 'w', encoding='utf-8') as f: f.write(story)
