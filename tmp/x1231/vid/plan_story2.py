# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
p = 'tmp/x1231/vid/story0104.md'
s = io.open(p, encoding='utf-8').read()
for a, b in (('3 お社からけむりがもくもく、金色の雲に乗った白いひげの小さな神様がぽん', '3 お社からけむりがもくもく、金色の雲に乗った白いひげの小さな神様が、薄着でぽん（すちこの案）'),
             ('4 神様の鼻にララちゃんのしっぽがふわっ→神様が大きなくしゃみ', '4 雪の中で薄着の神様がぶるぶる→寒くて大きなくしゃみ（しっぽで鼻をくすぐるのは馬の動画で使った＝使わない）'),
             ('6 みんなで追いかける（', '6 神様は赤いダウンジャケットと黄色いマフラー（ここから最後までずっと・すちこの案）。みんなで追いかける（')):
    assert a in s, a
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
p = 'plan.md'
L = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in L else '\n'
h, r = L.split(nl, 1)
n = '- 🎬 12/31 8:20 すちこ「神様が薄着で出て来て、寒くてくしゃみ／その後はダウンジャケット」＝お話 story0104.md を直した・お笑いの曲 a51ba30b はそのまま使える ▶ 見本の絵＝Downloads/hatsumode_owarai_0104_down2.png（mihon2 は薄着のくしゃみの場面に使える）・J-POP mado_jpop_0104_mihon2.png ▶ 送った絵が携帯で見えなかった → ページ https://claude.ai/artifact/SQfwpmZNsH9YC2cZV8v1cB と小さい JPEG で渡した（❓OK 待ち）▶ J-POP の曲は f010638e の前奏が10秒あったので作り直し＝b9aef787-4252-4d9d-ae3e-40d530a097cf・b8c0630f-5880-4171-bcfa-4d252b84d4f2（聞いて選ぶ）'
io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + n + nl + r)
