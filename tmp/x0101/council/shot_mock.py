# 見本を携帯の幅（390）で、押した後の形も撮る
import subprocess, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
h = open('tmp/x0101/council/mock/index.html', encoding='utf-8').read()
A = {'0': '', '1': "document.querySelectorAll('.card .fav')[0].click();document.querySelectorAll('.card .fav')[4].click();scrollTo(0,0)", '2': "document.getElementById('t2').click()", '3': "document.querySelector('[data-send]').click()", '4': "document.querySelectorAll('.card .fav')[0].click();document.querySelectorAll('.card .fav')[4].click();document.querySelector('[data-self]').click()"}
def shot(k):
    chk = "document.title='w'+document.documentElement.scrollWidth;"
    open(f'{S}m{k}.html', 'w', encoding='utf-8').write(h.replace('</body>', f'<script>window.onerror=e=>document.body.prepend("ERR "+e);{A[k]};if(document.documentElement.scrollWidth>innerWidth)document.body.prepend("はみ出し "+document.documentElement.scrollWidth)</script></body>'))
    open(f'{S}f{k}.html', 'w', encoding='utf-8').write(f'<body style="margin:0"><iframe src="m{k}.html" style="border:0;width:390px;height:1100px"></iframe>')
    subprocess.run([C, '--headless=new', '--disable-gpu', '--allow-file-access-from-files', f'--user-data-dir={S}chr{k}', '--hide-scrollbars', '--window-size=500,1100', f'--screenshot={S}m{k}.png', f'file:///{S}f{k}.html'], timeout=50, capture_output=True)
    return Image.open(f'{S}m{k}.png').convert('RGB').crop((0, 0, 390, 1100))
with ThreadPoolExecutor(2) as ex: I = list(ex.map(shot, A))
o = Image.new('RGB', (400 * 5, 1100), 'gray')
for i, m in enumerate(I): o.paste(m, (i * 400, 0))
o.save(S + 'mock.png')
