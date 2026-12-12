import base64, io, sys
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/Downloads/'
OUT = 'C:/Users/user/oshinavi/tmp/x1212/vid/look1216/'
import os; os.makedirs(OUT, exist_ok=True)

def uri(p, col):
    im = Image.open(p).convert('RGBA')
    bb = im.getbbox()
    im = im.crop((max(0, bb[0]-20), max(0, bb[1]-20), min(im.width, bb[2]+20), min(im.height, bb[3]+20)))
    bg = Image.new('RGBA', im.size, col + (255,))
    bg.alpha_composite(im)
    b = io.BytesIO(); bg.convert('RGB').save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

a = uri(D + 'hippie_1216_a.png', (200, 120, 70))
b = uri(D + 'sailor_1216_a1.png', (140, 190, 120))
html = '''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12月16日のまとめの姐さん</title>
<meta name="claude:search" content="まとめ動画に出る姐さんの絵の見本。ヒッピーの服でギターを弾く5人と、セーラー服の6人を並べて見せるページ。">
<style>body{margin:0;background:#1c1424;color:#fff;font:17px/1.6 "Zen Maru Gothic",sans-serif}main{max-width:900px;margin:auto;padding:18px}
h1{font-size:30px;line-height:1.2;margin:8px 0 18px}h2{font-size:21px;margin:26px 0 8px}img{width:100%;border-radius:12px;display:block}p{margin:6px 0}</style></head><body><main>
<h1>12月16日のまとめ　姐さんの見本</h1>
<h2>① お笑い（70年代フォーク）</h2><img src="''' + a + '''" alt="ヒッピーの服でギターを抱いて座る姐さん5人">
<p>路上に座ってギターを弾く5人。見せ場では1人ずつ、レコード屋の窓に演奏する姿が映るの。</p>
<h2>② J-POP（新しい学校のリーダーズの日）</h2><img src="''' + b + '''" alt="セーラー服の姐さん6人">
<p>セーラー服の6人のそろった振り付けの1コマ目。1人ずつアクロバットの見せ場があって、最後は組体操のピラミッドで止まるの。</p>
</main></body></html>'''
io.open(OUT + 'index.html', 'w', encoding='utf-8').write(html)
print('ok', len(html))
