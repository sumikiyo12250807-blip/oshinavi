# 見本：水谷豊のページの先頭に「先に来る締切」を出した形を作り、いまの形と並べた絵にする（本物のページは触らない）
import glob, html, io, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
N = '36386'; D = 'C:/Users/user/oshinavi/tmp/x0101/council/'
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
h = io.open(f'artist/{N}.html', encoding='utf-8').read()
print(re.findall(r'<title>.*?</title>|<p class="pre">.*?</p>|<li>.*?</li>', h))
h = re.sub(r'<script(?![^>]*ld\+json).*?</script>', '', h, flags=re.S).replace('../', '../../../')
p = re.search(r'<p class="pre">.*?</p>', h).group(0)
e = re.search(r'<li><span class="st">販売中（〜(1/17\(.\))）</span> ([^<]*)', h)
ty = e.group(2).split('〜1/17')[0]
new = f'<p class="pre"><b>いま受付中：{e.group(1)}まで</b> {ty}</p>' + p
a = h; b = h.replace(p, new)
b = re.sub(r'<title>(.*?)（次は.*?発売）', lambda m: f'<title>{m.group(1)}（{e.group(1)}まで受付中）', b)
print('見本の題', re.search(r'<title>(.*?)</title>', b).group(1)); print('見本の先頭', re.sub('<[^>]+>', ' ', new))
io.open(D + 's_now.html', 'w', encoding='utf-8').write(a); io.open(D + 's_new.html', 'w', encoding='utf-8').write(b)
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
I = []
for k in ('now', 'new'):
    subprocess.run([C, '--headless=new', '--disable-gpu', f'--user-data-dir={S}chr', '--hide-scrollbars', '--window-size=500,900', f'--screenshot={S}s_{k}.png', f'file:///{D}s_{k}.html'], timeout=50, capture_output=True)
    I.append(Image.open(f'{S}s_{k}.png').convert('RGB'))
W, H = I[0].size; o = Image.new('RGB', (W * 2 + 30, H + 60), 'white'); d = ImageDraw.Draw(o); f = ImageFont.truetype('C:/Windows/Fonts/meiryob.ttc', 28)
for i, (im, t) in enumerate(zip(I, ('いまの形', '見本（先に来る締切を上に）'))): o.paste(im, (i * (W + 30), 60)); d.text((i * (W + 30) + 12, 12), t, fill='black', font=f)
o.save(D + 'sample1.png'); print(o.size)
