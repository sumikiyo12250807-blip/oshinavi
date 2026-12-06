# -*- coding: utf-8 -*-
# 12/6夕 すちこ「リオの姐さんが奥から来る時カクカク揺れてる・昭和の姐さんの階段の降り方が気になる」
#  ① 大きさを 0.02 きざみ→0.004 きざみ（大きさが段々に跳ねていたのがカクカクの元）・覚えておく数は 600 まで
#  ② リオ：歩く速さを一定に（はじめゆっくり→急ぐ をやめる）・上下の弾みを尖った |sin| → なめらかな山に・小さく
#  ③ 昭和：段の線（背景の 7 段）に足を合わせて、1拍ごとに「ふわっと前へ降りて→着地でひざを曲げて沈む→戻る」
#          着地の 0.25 拍だけひざを曲げたコマ（3）・左右へ少しずつ体を振る（足を替える感じ）
import io
P = 'C:/Users/user/oshinavi/tmp/video/port_render1210.py'
s = io.open(P, encoding='utf-8').read()

old = """    s = round(s / 0.02) * 0.02
    key = (n, k, s, flip)
    if key not in RIOC:"""
new = """    s = round(s / 0.004) * 0.004
    key = (n, k, s, flip)
    if len(RIOC) > 600:
        RIOC.clear()
    if key not in RIOC:"""
assert old in s; s = s.replace(old, new)

old = """            if u < 6:                        # 奥から手前へ（1拍に一歩・足を出すたび少し上下）
                w = _ease(u / 6)
                sc = 0.34 + 0.66 * w
                base = 530 + (SOLO_BASE - 530) * w
                x = W // 2 + side * 160 * (1 - w)
                k = SEQ[int(u) % len(SEQ)]
                hop = 6 * abs(math.sin(math.pi * u)) * sc
                ang = 0"""
new = """            if u < 6:                        # 奥から手前へ（一定の速さ・着く前だけ少しゆるめる・弾みはなめらかな小さい山）
                w0 = u / 6
                w = w0 if w0 < 0.85 else 0.85 + 0.15 * _ease((w0 - 0.85) / 0.15)
                sc = 0.34 + 0.66 * w
                base = 530 + (SOLO_BASE - 530) * w
                x = W / 2 + side * 160 * (1 - w)
                k = SEQ[int(u * 2) % len(SEQ)]   # 半拍に1コマ（足の運びを細かく）
                hop = 3.0 * (math.sin(math.pi * u * 2) ** 2) * sc
                ang = 1.2 * math.sin(math.pi * u * 2)"""
assert old in s; s = s.replace(old, new)

old = """            if u < SH_DOWN:                  # 1拍に1段（拍の頭で降りて、少し沈んで戻る）
                st = int(u) + _ease((u % 1) / 0.35)
                w = min(st, SH_DOWN) / SH_DOWN
                sc = 0.40 + 0.60 * w
                base = STEP_TOP + (SOLO_BASE - STEP_TOP) * w
                dip = 8 * math.sin(math.pi * min(1.0, (u % 1) / 0.5)) * sc
                k, ang, x = 1, 0, W // 2
                base += dip"""
new = """            if u < SH_DOWN:                  # 1拍に1段：前半0.5拍でふわっと次の段へ（弧）→ 着地でひざを曲げて沈む → 戻る
                i0, f = int(u), u % 1
                def _sy(i):                  # 背景の段の踏み面（1080 の高さで 225〜705・7段）に足をのせる
                    return SOLO_BASE if i >= SH_DOWN else 225 + 68.57 * (i + 0.75)
                m = _ease(min(1.0, f / 0.5))
                y = _sy(i0) + (_sy(i0 + 1) - _sy(i0)) * m
                arc = -14 * math.sin(math.pi * min(1.0, f / 0.5))
                land = math.sin(math.pi * min(1.0, max(0.0, (f - 0.5) / 0.4))) if f > 0.5 else 0
                w = (i0 + m) / SH_DOWN
                sc = 0.40 + 0.60 * w
                base = y + (arc + 7 * land) * sc
                k = 3 if 0.5 < f < 0.8 else 1
                lr = 1 if i0 % 2 == 0 else -1
                x = W / 2 + 10 * sc * lr * math.sin(math.pi * min(1.0, f / 0.5))
                ang = 2.0 * lr * math.sin(math.pi * min(1.0, f / 0.5))"""
assert old in s; s = s.replace(old, new)
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
