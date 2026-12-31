# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
t = '''
### お笑いの8場面（ハプニングの中身・神様の見た目はあたしの案）
1 雪の朝の神社。赤と金の晴れ着のねえさんが、ぶんちゃんとララちゃんと鳥居をくぐる
2 お賽銭を入れて鈴をがらんがらん。ぶんちゃんは鈴のひもにぶらさがる
3 お社からけむりがもくもく、金色の雲に乗った白いひげの小さな神様がぽん
4 神様の鼻にララちゃんのしっぽがふわっ→神様が大きなくしゃみ
5 おみくじの箱がひっくり返って、おみくじが全部空へ
6 みんなで追いかける（ぶんちゃんジャンプ・ララちゃんは頭の上に1枚・ねえさんも1枚）＝見本の絵
7 神様もいっしょに、せーので開く→全部「大吉」
8 みんなでばんざい。大きなおみくじに「大吉 oshinavi.jp」（文字は手元で入れる）
'''
p = 'tmp/x1231/vid/story0104.md'
s = io.open(p, encoding='utf-8').read()
if '8場面' not in s: io.open(p, 'a', encoding='utf-8').write(t)
p = 'plan.md'
L = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in L else '\n'
h, r = L.split(nl, 1)
n = '- 🎬 12/31 8時すぎ すちこ「初詣がいいわ お笑いの方は」＝1/4 お笑いは「みんな大吉の初詣」に替えた（だるまさんはやめ）・J-POP は「窓にかいた星」で OK ▶ お話 tmp/x1231/vid/story0104.md・歌詞 suno_owarai_0104j.txt（作り直した・食い違い0）▶ 曲＝お笑い a51ba30b-c3d5-4d04-be3f-010ae2f1bd32（85秒・聞き取り よい）／0f9e8e96 は予備・J-POP 05e2e123 は「よっか」が「とおか」に聞こえる＝使わない・f010638e は歌い出しと「ほか」を確かめ中（まだ落としていない）▶ 見本の絵 Downloads/hatsumode_owarai_0104_mihon2.png・mado_jpop_0104_mihon2.png を送った（❓OK 待ち＝残りを描かない）▶ Gemini のチャット＝お笑い app/215c22b944592408・J-POP app/605f0b0aad1e3f46（保存は img を canvas に描く）\n- 🆕 12/31 すちこ「どうして新着が減らないの？」＝CoRich 200枚は番人（gate_corich_slots・12/9 からある）があるのに「無い」と書いて外していた＝あたしの手落ち → assign31.py に CoRich とチケットボードを足した（assign_fix.py）・TicketDive の札なし570は名前の検索の係がいる'.replace('\n', nl)
io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + n + nl + r)
