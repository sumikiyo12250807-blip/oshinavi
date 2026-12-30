# 記事・一覧・お問い合わせに css/neon_sub.css を付ける（add_nav に1行足して pickup_nav.py を回す）→ 4ページ撮る
import io, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.stdout.reconfigure(encoding='utf-8')
p = 'tools/pickup_nav.py'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
if 'neon_sub.css' not in s:
    a = nl.join(["    if 'id=\"pkToTop\"' not in t:", ''])
    assert s.count(a) == 1
    b = nl.join(["    if 'neon_sub.css' not in t:   # 12/30 トップと同じ「トリプルネオン」の色（css/neon_sub.css）",
                 "        up = '../../' if '../../index.html' in t else '../'",
                 "        t = t.replace('</head>', '<link rel=\"stylesheet\" href=\"' + up + 'css/neon_sub.css?v=1230a\">' + nl + '</head>', 1)", ''])
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b + a))
print(subprocess.run([sys.executable, '-X', 'utf8', p], capture_output=True, text=True, encoding='utf-8').stdout)
s = io.open('contact.html', encoding='utf-8', newline='').read()
if 'neon_sub.css' not in s: io.open('contact.html', 'w', encoding='utf-8', newline='').write(s.replace('</head>', '<link rel="stylesheet" href="css/neon_sub.css?v=1230a">\n</head>', 1))
import glob
bad = []
for f in glob.glob('pickup/**/*.html', recursive=True):
    m = re.search(r'href="([^"]*neon_sub\.css)', io.open(f, encoding='utf-8').read())
    if not m or not os.path.exists(os.path.join(os.path.dirname(f), m.group(1))): bad.append(f)
print('色の場所が合わないページ', bad)
D = 'tmp/x1230/design/'; ch = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe') if os.path.exists(p))
def f(a):
    n, u = a; t = io.open(u, encoding='utf-8').read(); t = re.sub(r'<script[^>]*src="https://www\.googletagmanager[^>]*></script>', '', t).replace('<head>', '<head><base href="file:///' + R + u + '">', 1)
    io.open(D + n + '.html', 'w', encoding='utf-8').write(t)
    subprocess.run([ch, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=500,2300', '--virtual-time-budget=4000', '--user-data-dir=' + os.environ['TEMP'].replace('\\', '/') + '/sb_' + n, '--screenshot=' + R + D + n + '.png', 'file:///' + R + D + n + '.html'], capture_output=True, timeout=60)
with ThreadPoolExecutor(2) as x: list(x.map(f, [('s1', 'pickup/a/londonway2704.html'), ('s2', 'pickup/index.html'), ('s3', 'contact.html'), ('s4', 'pickup/2026-11-08/eliza.html')]))
from PIL import Image
W = Image.new('RGB', (2060, 2300), '#888')
for i in range(4): W.paste(Image.open(D + 's%d.png' % (i + 1)).convert('RGB'), (i * 520, 0))
W.save(D + 'sub.png')
