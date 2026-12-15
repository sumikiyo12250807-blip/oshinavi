# 聖歌隊のコマの透明の割合（もや）を数えて、暗い地に重ねた見本を作る：python look_choir.py <番号>
import sys
from PIL import Image
n = sys.argv[1]
im = Image.open('C:/Users/user/Downloads/choir_1220_%s.png' % n).convert('RGBA')
h = im.getchannel('A').histogram()
t = sum(h)
print(im.size, '透明', round(sum(h[:10]) / t, 3), '半透明', round(sum(h[10:245]) / t, 4))
bg = Image.new('RGBA', im.size, (20, 20, 40, 255))
bg.alpha_composite(im)
bg.convert('RGB').resize((768, 512)).save('C:/Users/user/oshinavi/tmp/video/matome1220p/look_choir%s.png' % n)
