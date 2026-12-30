# 本物の index.html を撮る（携帯500・細い携帯は枠の中に360・パソコン1280）＋絞った時（?genre=sports / owarai）
import os, subprocess, re, io
from concurrent.futures import ThreadPoolExecutor
R = 'C:/Users/user/oshinavi/'; os.chdir(R); D = 'tmp/x1230/design/'
s = io.open('index.html', encoding='utf-8', newline='').read()
s = re.sub(r'<script[^>]*src="https://www\.googletagmanager[^>]*></script>', '', s).replace("gtag('config'", "void('config'").replace('<head>', '<head><base href="file:///' + R + '">', 1)
io.open(D + 'real.html', 'w', encoding='utf-8', newline='').write(s)
io.open(D + 'f360.html', 'w').write('<body style="margin:0;background:#888"><iframe src="real.html" style="width:360px;height:3300px;border:0"></iframe>')
ch = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe') if os.path.exists(p))
J = [('r500', 'real.html', '500,3300'), ('r360', 'f360.html', '500,3300'), ('r1280', 'real.html', '1280,2300'), ('rsp', 'real.html?genre=sports', '500,2400'), ('row', 'real.html?genre=owarai', '500,2400')]
def f(a):
    n, u, w = a
    subprocess.run([ch, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=' + w, '--virtual-time-budget=9000', '--user-data-dir=' + os.environ['TEMP'].replace('\\', '/') + '/dz_' + n, '--screenshot=' + R + D + n + '.png', 'file:///' + R + D + u], capture_output=True, timeout=110)
    return n, os.path.exists(D + n + '.png')
with ThreadPoolExecutor(2) as p: print(list(p.map(f, J)))
