# -*- coding: utf-8 -*-
# 神様・星を大きくした見本2枚：あごの水色 → ページ → 携帯の幅で見る小さい絵／決まりを memory と plan に
import io, re
from PIL import Image
s = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/chin9.py', encoding='utf-8').read()
exec(s[:s.index("a = go(")])
O = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
a = go('hatsumode_owarai_0104_big1.png', 'hatsumode_owarai_0104_big2.png', [(284, 384), (304, 382), (324, 377), (340, 370), (356, 359), (369, 344)], (329, 367), (25, 8), -23, (200, 220, 420, 440), .44, 130)
b = go('mado_jpop_0104_big1.png', 'mado_jpop_0104_big2.png', [(345, 398), (370, 407), (391, 410), (409, 409), (426, 405), (443, 394), (457, 382)], (405, 402), (27, 7), -6, (300, 220, 520, 440), .50, 170)
z = Image.new('RGB', (1800, 900)); z.paste(a, (0, 0)); z.paste(b, (900, 0)); z.save(O + 'z_chin3.png')
t = io.open(O + 'mk_mihon_page.py', encoding='utf-8').read()
i, k = t.index('A = ['), t.index("b = ''.join(")
t = t[:t.index("go('hatsumode")] + t[t.index('O = '):i] + '''A = [('お笑い① くしゃみの瞬間', '薄着の神様が、寒くて大きなくしゃみ', j('hatsumode_owarai_0104_big2.png', 'mihon_o3.jpg')),
     ('お笑い② そのあとの神様', 'おみくじを全部つかまえたあと。ここから最後までダウンジャケット', j('hatsumode_owarai_0104_down2.png', 'mihon_kami.jpg', (930, 130, 1230, 460), 800)),
     ('J-POP「窓にかいた星」', '遊びに来た星も大きくしたわ', j('mado_jpop_0104_big2.png', 'mihon_j3.jpg'))]
''' + t[k:]
io.open(O + 'mk_mihon_page.py', 'w', encoding='utf-8').write(t)
exec(t)
w = Image.new('RGB', (740, 240), 'black')
for n, f in enumerate(('hatsumode_owarai_0104_big2.png', 'mado_jpop_0104_big2.png')): w.paste(Image.open(D + f).resize((360, 240), Image.LANCZOS), (n * 380, 0))
w.save(O + 'z_phone.png')
p = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/feedback_anesan_video_rules.md'
m = io.open(p, encoding='utf-8').read()
H = '## 🆕🚨 12/28 顔のお手本はこれ'
assert m.count(H) == 1
m = m.replace(H, '''## 🆕🚨 12/31 お話の主役は大きく＝携帯の画面で見えるか確かめてから見せる
すちこ「神様が小さくて見えにくい　大抵の人が携帯で見る　携帯の上の3分の1くらいの大きさで表示される　猫たちより小さく描いたら見えにくい　54歳で老眼だから映らなそう　（YouTube の）ヘビーユーザーが65歳男性って書いてあった　もう少し大きくお願いします」
- その場面でいちばん大事な物（神様・星・おみくじ）は、ねえさんと同じくらいか、少なくともねこの顔より大きく、手前に描いてもらう。背景は遠く・すっきり
- 見せる前に幅360に縮めて見て、何が起きているか一目で分かるかを確かめる
- 1枚の絵の中で時の順番をまぜない（くしゃみのあとの服なのに紙が飛んでいた＝すちこ「いつの絵なの？」）
- ✅ 通った頼み方の例は tmp/x1231/vid/story0104.md の場面5（「画面の右半分を占めるほど大きく、女性と同じくらい、いちばん手前」）
- 同じ仕掛けを使い回さない（ねこのしっぽで鼻をくすぐる＝馬の動画で使った）＝お話を出す前に前の動画のお話を見返す

''' + H)
m = re.sub(r'\n## .{0,4}🆕🚨 12/31', '\n## 🆕🚨 12/31', m, count=1)
io.open(p, 'w', encoding='utf-8').write(m)
q = 'C:/Users/user/oshinavi/plan.md'
L = io.open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in L else '\n'
h1, r = L.split(nl, 1)
io.open(q, 'w', encoding='utf-8', newline='').write(h1 + nl + '- 🎬 12/31 8時台 すちこ「神様が小さくて見えにくい もう少し大きく」＝見本を描き直した：お笑い Downloads/hatsumode_owarai_0104_big2.png・J-POP mado_jpop_0104_big2.png（星も大きく）＝**この2枚が見本の正**（❓OK 待ち・残りを描かない）▶ ダウンの神様は紙を全部つかまえたあとだけ ▶ 決まりは memory feedback_anesan_video_rules の 12/31 の段' + nl + r)
