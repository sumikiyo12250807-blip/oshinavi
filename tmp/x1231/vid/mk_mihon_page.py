# ダウンの神様の絵にあごの水色 → 携帯で見えるページ（絵はページの中に埋めこむ）と小さい JPEG
import base64, io
from PIL import Image
s = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/chin9.py', encoding='utf-8').read()
exec(s[:s.index("a = go(")])
O = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
def j(src, out, box=None, w=1080):
    im = Image.open(D + src).convert('RGB')
    if box: im = im.crop(box)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(O + out, quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(open(O + out, 'rb').read()).decode()
A = [('お笑い① くしゃみの瞬間', '薄着の神様が、寒くて大きなくしゃみ', j('hatsumode_owarai_0104_big2.png', 'mihon_o3.jpg')),
     ('お笑い② そのあとの神様', 'おみくじを全部つかまえたあと。ここから最後までダウンジャケット', j('hatsumode_owarai_0104_down2.png', 'mihon_kami.jpg', (930, 130, 1230, 460), 800)),
     ('J-POP「窓にかいた星」', '遊びに来た星も大きくしたわ', j('mado_jpop_0104_big2.png', 'mihon_j3.jpg'))]
b = ''.join('<section><h2>%s</h2><p>%s</p><img alt="%s" src="%s"></section>' % (t, c, c, u) for t, c, u in A)
h = '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>1月4日の動画の見本の絵</title>
<meta name="claude:search" content="動画に使う見本の絵を携帯で大きく見るページ。初詣の絵と、窓にかいた星の絵が縦に並ぶ。">
<meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{margin:0;background:#7d1420;color:#fff;font:18px/1.6 "Hiragino Maru Gothic ProN","Noto Sans JP",sans-serif;color-scheme:dark}
main{max-width:1000px;margin:auto;padding:16px 0 40px}section{margin:0 0 32px}h1,h2,p{margin:0;padding:0 16px}h1{font-size:26px;line-height:1.3;margin-bottom:20px}h2{font-size:22px;line-height:1.35;color:#ffd86b}p{margin-bottom:10px}img{display:block;width:100%;height:auto}
</style></head><body><main><h1>1月4日の動画の見本の絵</h1>''' + b + '</main></body></html>'
io.open(O + 'mihon0104.html', 'w', encoding='utf-8').write(h); print(len(h))
