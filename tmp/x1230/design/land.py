# 絞って開いた時の着地を測る：いまの画面(real.html)と、見た目を変える前(HEAD の index.html)で、件数の行と1枚目のカードが上の帯に隠れないか
import io, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
R = 'C:/Users/user/oshinavi/'; os.chdir(R); D = 'tmp/x1230/design/'
P = '<script>window.addEventListener("load",function(){setTimeout(function(){var h=document.querySelector("header").getBoundingClientRect().bottom,m=document.querySelector(".result-meta").getBoundingClientRect().top,b=document.querySelector("#narrowBar").getBoundingClientRect().top,c=document.querySelector(".event-card").getBoundingClientRect().top;document.title="LAND 帯の下"+Math.round(h)+" 件数"+Math.round(m)+" 絞り込み"+Math.round(b)+" カード"+Math.round(c)+" y"+Math.round(scrollY)},4000)})</script>'
def prep(s, n):
    s = re.sub(r'<script[^>]*src="https://www\.googletagmanager[^>]*></script>', '', s).replace("gtag('config'", "void('config'").replace('<head>', '<head><base href="file:///' + R + '">' + P, 1)
    io.open(D + n, 'w', encoding='utf-8', newline='').write(s)
prep(io.open('index.html', encoding='utf-8', newline='').read(), 'land_new.html')
prep(subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8'), 'land_old.html')
ch = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe') if os.path.exists(p))
def f(a):
    f_, q = a
    o = subprocess.run([ch, '--headless=new', '--disable-gpu', '--window-size=500,900', '--virtual-time-budget=9000', '--user-data-dir=' + os.environ['TEMP'].replace('\\', '/') + '/ld_' + f_[5:8] + q[-3:], '--dump-dom', 'file:///' + R + D + f_ + q], capture_output=True, timeout=110).stdout.decode('utf-8', 'replace')
    m = re.search(r'LAND [^<]*(?=</title>)', o); return f_, q, m and m.group(0)
J = [(f_, q) for q in ('?genre=sports', '?genre=owarai', '?status=urgent') for f_ in ('land_old.html', 'land_new.html')]
with ThreadPoolExecutor(3) as p:
    for r in p.map(f, J): print(*r)
