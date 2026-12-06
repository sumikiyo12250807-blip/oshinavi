# -*- coding: utf-8 -*-
# 姐さんが海の上に浮いて見えた → 水平線をもっと上（260）・遊歩道を 335 から（画面 500〜）＝奥から歩いてくる足もとが石畳の上になる
#   山は低く（0.65 倍）・ヤシも上へ・字幕の下（遊歩道の下の方）は暗くして字を読みやすく
import io, re
P = 'C:/Users/user/oshinavi/tmp/video/matome1210o/mk_rio.py'
s = io.open(P, encoding='utf-8').read()
s = s.replace('HOR = 330          # 水平線', 'HOR = 260          # 水平線').replace('SAND = 420         # 砂浜の始まり', 'SAND = 300         # 砂浜の始まり').replace('PROM = 470         # 遊歩道の始まり', 'PROM = 335         # 遊歩道の始まり')
# 山の高さ HOR - n を 0.65 倍
s = re.sub(r'HOR - (\d+)', lambda m: 'HOR - %d' % round(int(m.group(1)) * 0.65) if int(m.group(1)) >= 40 and int(m.group(1)) <= 290 and 'sy' not in m.group(0) else m.group(0), s)
s = s.replace("for pm, x, y, ph in ((PALM_L, -150, -150, 0), (PALM_R, W - 210, -60, 1.7)):", "for pm, x, y, ph in ((PALM_L, -150, -300, 0), (PALM_R, W - 210, -200, 1.7)):")
old = "    im.paste(Image.blend(PROM_D, PROM_N, pe), (0, PROM))\n"
new = old + "    im.paste((14, 10, 26), (0, PROM), DARK)\n"
assert old in s
s = s.replace(old, new)
s = s.replace("PROM_N = Image.blend(PROM_D, Image.new('RGB', PROM_D.size, (20, 18, 40)), 0.62)",
              "PROM_N = Image.blend(PROM_D, Image.new('RGB', PROM_D.size, (20, 18, 40)), 0.62)\nDARK = Image.new('L', (W, H - PROM), 0)\n_dd = ImageDraw.Draw(DARK)\nfor _y in range(H - PROM):\n    _dd.line([(0, _y), (W, _y)], fill=int(150 * min(1.0, max(0.0, (_y - 90) / 160))))")
assert 'DARK = Image.new' in s
io.open(P, 'w', encoding='utf-8').write(s)
print('ok', [l for l in s.splitlines() if 'HOR - ' in l][:3])
