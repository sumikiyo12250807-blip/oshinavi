# -*- coding: utf-8 -*-
# render1208.py：流れる字幕・見出しの2行目・最後の oshinavi.jp の字の色を CFG で変えられるように（白地の背景＝12/8 J-POP 用）
#  NAMEC（名前・既定は白）・TAILC（県と先行・既定は薄い青白）・LINEC（行の区切り線・既定は半透明の白）
import io
p = 'C:/Users/user/oshinavi/tmp/video/render1208.py'
s = io.open(p, encoding='utf-8').read()
R = [
    ("'oshinavi.jp で発売時刻をチェック', f(FB, 32), (255, 255, 255, 255)", "'oshinavi.jp で発売時刻をチェック', f(FB, 32), CFG.get('NAMEC', (255, 255, 255, 255))", 1),
    ("fill=(255, 255, 255, 255), anchor='lm', stroke_width=6", "fill=CFG.get('NAMEC', (255, 255, 255, 255)), anchor='lm', stroke_width=6", 2),
    ("fill=(235, 240, 255, 255)", "fill=CFG.get('TAILC', (235, 240, 255, 255))", 2),
    ("fill=(255, 255, 255, 110), width=2", "fill=CFG.get('LINEC', (255, 255, 255, 110)), width=2", 1),
    ("fill=(255, 255, 255, 255), anchor='mm', stroke_width=7", "fill=CFG.get('NAMEC', (255, 255, 255, 255)), anchor='mm', stroke_width=7", 1),
]
for a, b, n in R:
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
s = s.replace("TAILC=(110, 60, 40, 255), bounce=0),", "TAILC=(110, 60, 40, 255), LINEC=(150, 20, 40, 90), bounce=0),")
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
