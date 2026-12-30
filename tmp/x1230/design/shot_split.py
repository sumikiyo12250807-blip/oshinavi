# 本物の index.html から数十枚だけ抜いて、携帯500/360・パソコン1280 で撮る（本物の部品と css をそのまま使う）
import io, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'; os.chdir(R); D = 'tmp/x1230/design/'
import compact_events as C
from PIL import Image
s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = [e for e in C.load(s) if e.get('verified')]
pick, seen = [], set()
def add(f, n):
    k = 0
    for e in E:
        if k < n and e['id'] not in seen and f(e): pick.append(e); seen.add(e['id']); k += 1
T = lambda e: e.get('tickets') or []
add(lambda e: '大川興業のインデペンデンス' in e['name'], 1)
add(lambda e: e['id'] == 71665, 1)
add(lambda e: any('一般発売' in t['type'] and 'fany' in (t.get('url') or '') and not t.get('soldout') for t in T(e)) and any('pia.jp' in (t.get('url') or '') and '一般発売' in t['type'] and not t.get('soldout') for t in T(e)) and len(T(e)) < 5, 2)  # SPLIT
add(lambda e: e['artist'].strip()==e['name'].strip() and len(T(e))==1 and e['date']>'2027-01-03', 1)  # SOLO
add(lambda e: len(e['artist'])>150 and len(T(e))==1, 1)
add(lambda e: (e.get('vcBanner') or {}).get('kind') == 'prods' and (e.get('links') or {}).get('amazon'), 1)
add(lambda e: any(t.get('soldout') for t in T(e)) and any(t.get('saleUntilSoldOut') for t in T(e)), 1)
add(lambda e: e.get('showSalePeriod') and e.get('date', '') > '2027-02', 1)
add(lambda e: any('fany' in (t.get('url') or '') for t in T(e)) and any('pia.jp' in (t.get('url') or '') for t in T(e)), 2)
add(lambda e: e.get('longrun'), 1)
add(lambda e: len(T(e)) > 6 and e.get('genre') == 'rock' and e.get('date', '') > '2027-04', 1)
add(lambda e: e['id'] in (36750, 45970, 1308), 3)
h = s[:s0] + C.dump(pick, True, '\r\n') + s[end:]
h = re.sub(r'<script[^>]*src="https://www\.googletagmanager[^>]*></script>', '', h).replace("gtag('config'", "void('config'").replace('<head>', '<head><base href="file:///' + R + '"><style>*,*::before,*::after{transition:none!important}</style>', 1)
i = h.rindex('</body>')
op = '<script>0&&setTimeout(function(){document.querySelectorAll(".genre-group-toggle")[1].click();scrollTo(0,0)},1200)</script>'
io.open(D + 'real2.html', 'w', encoding='utf-8', newline='').write(h); io.open(D + 'real2o.html', 'w', encoding='utf-8', newline='').write(h[:i] + op + h[i:])
ch = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe') if os.path.exists(p))
def shot(a):
    n, src, w, hh = a
    # 細い幅は窓が500より狭くならない＝枠(iframe)に入れて撮る
    if w < 500:
        io.open(D + f'if_{n}.html', 'w', encoding='utf-8').write(f'<body style="margin:0;background:#333"><iframe src="file:///{R}{D}{src}" style="border:0;width:{w}px;height:{hh}px"></iframe>'); src = f'if_{n}.html'
    subprocess.run([ch, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1.5', f'--window-size={max(w,500)},{hh}', '--virtual-time-budget=9000', '--user-data-dir=' + os.environ['TEMP'].replace('\\', '/') + '/v2_' + n, f'--screenshot={R}{D}v3_{n}.png', f'file:///{R}{D}{src}'], capture_output=True, timeout=90)
    im = Image.open(D + f'v3_{n}.png').convert('RGB')
    if w < 500: im = im.crop((0, 0, round(w * 1.5), im.height))
    im.save(D + f'v3_{n}.png'); return n, im.size

pick2=[e for e in pick if e["id"] in (1233,29498)]
h=h.replace(C.dump(pick,True,"\r\n"),C.dump(pick2,True,"\r\n"))
ids=[54161,pick[-1]["id"]]  # ONLY
sc = '<script>setTimeout(function(){document.querySelector(".event-card").scrollIntoView();scrollBy(0,-70);var w=innerWidth,o=[].filter.call(document.querySelectorAll(".event-card *"),function(x){return x.getBoundingClientRect().right>w+1}).length;document.title="x";},1500)</script>'
j = h.rindex('</body>'); io.open(D + 'split.html', 'w', encoding='utf-8', newline='').write(h[:j] + sc + h[j:])
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(shot, [('p320', 'split.html', 320, 1600), ('p390', 'split.html', 390, 1600)]): print(x)
a = Image.open(D + 'v3_p320.png'); b = Image.open(D + 'v3_p390.png'); H = 2400
for k in range(1):
    c = Image.new('RGB', (a.width + b.width + 20, H), '#666'); c.paste(a.crop((0, k * H, a.width, (k + 1) * H)), (0, 0)); c.paste(b.crop((0, k * H, b.width, (k + 1) * H)), (a.width + 20, 0)); c.save(D + f'split_s{k}.png')
print([e['id'] for e in pick])
