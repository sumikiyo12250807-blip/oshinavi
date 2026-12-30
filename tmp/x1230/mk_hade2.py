# 見本その2：前の見本（new.html）の上のほうに「いちばん近い公演のホテル」を大きく足す（サイトのファイルは書かない）
import io, os, re, subprocess
from PIL import Image
R = 'C:/Users/user/oshinavi/'; os.chdir(R); H = 'tmp/x1230/hade/'
s = io.open(H + 'new.html', encoding='utf-8').read()
B = re.findall(r'<a [^>]*>(?:(?!</a>).)*btn_hotel_wide_blank(?:(?!</a>).)*</a>', s, flags=re.S); print(len(B), B[0][:700])
def key(b):
    m = re.search(r'(\d{1,2})月(\d{1,2})日', re.sub('<[^>]+>', '', b)); return (int(m.group(1)), int(m.group(2))) if m else (99, 99)
b = min(B, key=key); print(key(b))
box = ('<div class="yado"><div class="yt">🏨 いちばん近い公演の日のホテル</div>' + b + '<small>PR</small></div>')
css = '''<style>.yado{margin:14px 0;padding:14px 8px 8px;border:2px solid #ffd34d;border-radius:14px;background:linear-gradient(160deg,#2a1d05,#0d1330);box-shadow:0 0 18px #ffd34d88;text-align:center}
.yt{font-weight:bold;font-size:19px;color:#ffd34d;margin-bottom:10px}.yado small{color:#bbb;font-size:11px}.yado a.ab{display:block;width:100%;margin:0 auto 6px;text-align:left}</style>'''
a = s.replace('</head>', css + '</head>', 1); i = a.index('<div class="goods">'); a = a[:i] + box + a[i:]
io.open(H + 'new2.html', 'w', encoding='utf-8').write(a)
chrome = next(p for p in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe') if os.path.exists(p))
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=500,1400', '--virtual-time-budget=8000', '--user-data-dir=' + os.environ['TEMP'].replace('\\', '/') + '/hade_prof', '--screenshot=' + R + H + 'new2.png', 'file:///' + R + H + 'new2.html'], capture_output=True, timeout=60)
x, y = Image.open(H + 'now.png').convert('RGB'), Image.open(H + 'new2.png').convert('RGB')
w = Image.new('RGB', (x.width + y.width + 20, max(x.height, y.height)), 'white'); w.paste(x, (0, 0)); w.paste(y, (x.width + 20, 0)); w.save(H + 'pair2.png')
