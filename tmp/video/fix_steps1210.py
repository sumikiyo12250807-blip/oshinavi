# -*- coding: utf-8 -*-
# 12/6夕 すちこ「両足で飛び降りる感じ・右足を出した画像と左足を出した画像を交互に出せば歩いて段を降りるように見える」
#  ① 切り抜きに 4コマ目（右足を下の段へ）・5コマ目（左足を下の段へ）を足す（1コマ目に大きさをそろえる）
#  ② J-POP の動画は 5コマ読む（nk=5）
#  ③ 階段：1段ごとに右足→左足のコマを交互・体は上へ跳ねずに、その拍の前半でなめらかに下の段へ・着いたら 3px だけ体重が乗って沈む
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
c = io.open(V + 'matome1210p/cut_showa.py', encoding='utf-8').read()
old = "FR = {'a': ['showa_f1_1210', 'showa_f2_1210', 'showa_f3_1210']}[SET]"
if old in c:
    c = c.replace(old, "FR = {'a': ['showa_f1_1210', 'showa_f2_1210', 'showa_f3_1210', 'showa_f4_1210', 'showa_f5_1210']}[SET]   # 4=右足を下の段へ・5=左足を下の段へ（12/6夕）")
    io.open(V + 'matome1210p/cut_showa.py', 'w', encoding='utf-8').write(c)
s = io.open(V + 'port_render1210.py', encoding='utf-8').read()
old = "anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,\n              showa=True"
assert old in s, 'nk'
s = s.replace(old, "anchors={'a': 'anchor_a.json'}, nk=5, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,\n              showa=True")
a = s.index("            if u < SH_DOWN:                  # 1拍に1段：前半0.5拍でふわっと")
b = s.index("            elif u < CYC:                    # 手前で歌う")
new = """            if u < SH_DOWN:                  # 1拍に1段：右足→左足のコマを交互（すちこ）・前半0.6拍でなめらかに下の段へ・着いて少し沈む
                i0, f = int(u), u % 1
                def _sy(i):                  # 背景の段の踏み面（1080 の高さで 225〜705・7段）に足をのせる
                    return SOLO_BASE if i >= SH_DOWN else 225 + 68.57 * (i + 0.75)
                m = _ease(min(1.0, f / 0.6))
                y = _sy(i0) + (_sy(i0 + 1) - _sy(i0)) * m
                land = math.sin(math.pi * min(1.0, max(0.0, (f - 0.55) / 0.45))) if f > 0.55 else 0
                w = (i0 + m) / SH_DOWN
                sc = 0.40 + 0.60 * w
                base = y + 3 * land * sc
                k = 4 if i0 % 2 == 0 else 5
                lr = 1 if i0 % 2 == 0 else -1
                x = W / 2 + 6 * sc * lr * math.sin(math.pi * m)
                ang = 1.0 * lr * math.sin(math.pi * m)
"""
s = s[:a] + new + s[b:]
io.open(V + 'port_render1210.py', 'w', encoding='utf-8').write(s)
print('ok')
