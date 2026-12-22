# -*- coding: utf-8 -*-
# 12/22 すちこ「ぱくっとかぽーんの文字が邪魔して、大事な場面がよく見えない」＝音の文字を絵の枠の外（上）に出し、少し小さく
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
A = ("g = _clayword(s_, 110)", "g = _clayword(s_, 84)")
B = ("_paste(im, g, PXy + PWy - g.width + 10, PYy + 6 + int(g.height * (1 - sy) * 0.5))",
     "_paste(im, g, PXy + PWy - g.width - 10, max(0, PYy - BRy - g.height + 4) + int(g.height * (1 - sy) * 0.5))   # 12/22 絵の枠の外の上（絵にかぶせない）")
for f in ('stage_clay1226.py', 'render1226.py'):
    s = io.open(V + f, encoding='utf-8').read()
    for o, n in (A, B):
        assert s.count(o) == 1, (f, o)
        s = s.replace(o, n)
    io.open(V + f, 'w', encoding='utf-8').write(s)
print('ok')
