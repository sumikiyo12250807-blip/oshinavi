# 作り直した名前のページを全部読んで確かめる（読むだけ）＋水谷豊を白と暗い画面で撮る
import glob, html, os, re, subprocess, sys, collections, random
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
def look(f):
    h = open(f, encoding='utf-8').read(); m = re.search(r'<b>いま受付中：(\d+)/(\d+)\(.\)まで</b> ([^<]*)', h)
    x = {'枚数': 1, '古い絵': 'matsuko' in h, '新しい絵': 'btn_oshinavi_see' in h, '受付中の行': bool(m)}
    if not m: return f, x, None
    md = (int(m[1]), int(m[2])); ends = [(int(a), int(b)) for a, b in re.findall(r'<span class="st">販売中（〜(\d+)/(\d+)', h)]; nx = re.search(r'<b>次の発売：(\d+)/(\d+)', h)
    x['一覧に同じ締切がない'] = md not in ends; x['次の発売が先'] = not nx or md >= (int(nx[1]), int(nx[2])); x['今日以前'] = md <= (1, 1); x['題にない'] = f'（{m[1]}/{m[2]}(' not in re.search('<title>(.*?)</title>', h)[1]; x['券種が空'] = not m[3].strip()
    return f, x, (html.unescape(re.search('<h1>(.*?) の', h)[1]), f'{m[1]}/{m[2]}', html.unescape(m[3]))
with ThreadPoolExecutor(8) as ex: R = list(ex.map(look, glob.glob('artist/*.html')))
c = collections.Counter()
for _, x, _ in R: c.update({k: int(v) for k, v in x.items()})
print(dict(c)); H = [(f, r) for f, _, r in R if r]; random.seed(1)
for f, r in random.sample(H, min(14, len(H))): print(f, r)
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
h = re.sub(r'<script(?![^>]*ld\+json).*?</script>', '', open('artist/36386.html', encoding='utf-8').read(), flags=re.S).replace('../', 'file:///C:/Users/user/oshinavi/')
I = []
for k, q in (('dark', 'all'), ('light', 'print')):
    open(f'{S}a_{k}.html', 'w', encoding='utf-8').write(h.replace('(prefers-color-scheme: dark)', q))
    subprocess.run([C, '--headless=new', '--disable-gpu', f'--user-data-dir={S}chr', '--hide-scrollbars', '--window-size=500,760', f'--screenshot={S}a_{k}.png', f'file:///{S}a_{k}.html'], timeout=50, capture_output=True); I.append(Image.open(f'{S}a_{k}.png').convert('RGB'))
o = Image.new('RGB', (I[0].width * 2 + 20, I[0].height), 'gray'); o.paste(I[0], (0, 0)); o.paste(I[1], (I[0].width + 20, 0)); o.save('tmp/x0101/council/after_art.png')
