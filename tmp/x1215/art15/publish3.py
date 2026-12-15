# -*- coding: utf-8 -*-
# 12/12 昼 すちこ「3本の記事OK」＝記事3本（小田原・原田真二・坂本冬美）を pickup/a/ に組み、台帳 → pickup_list --apply（鍵の中）
#  → CD・宿のボタン → カードの記事ボタン → 画面の番人 → commit（夜の push で公開）＝tmp/x1204/art04/publish3.py の形
import glob, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D0 = 'tmp/x1215/art15/'
out = io.open(D0 + 'publish3.txt', 'w', encoding='utf-8')
def run(a, tag):
    r = subprocess.run(a if a[0] in ('node', 'git') else [sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('%s rc=%d\n%s\n%s\n' % (tag, r.returncode, r.stdout[-2000:], r.stderr[-800:])); out.flush()
    return r
A = [
 ('odawara', '中川家', 'R9年 2/12(金) 19:00 神奈川・小田原三の丸ホール 大ホール', '65050'),
 ('harada', '原田真二', 'R9年 3/13(土) 15:00 東京・R\'sアートコート（労音大久保会館）', '48679,40639,40699'),
 ('fuyumi', '坂本冬美', 'R9年 3/18(木) 14:30 埼玉・川口リリア・フカガワみらいホール メインホール ほか', '48598,49306,66536'),
]
bad = 0
for slug, q, shows, w in A:
    if os.path.exists('pickup/a/%s.html' % slug):
        continue  # 1回目で書いて台帳にも載せた＝2回目は書き直さない（公演名の「。」で apply_pickup が止まったのを直して回し直す分）
    r = run(['tools/pickup_article.py', D0 + slug + '.md', slug, '--q', q, '--shows-head', '発売になる公演', '--shows', shows, '--watch', w], slug)
    bad += r.returncode != 0 or not os.path.exists('pickup/a/%s.html' % slug)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pickup_1212'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    bad += run(['tools/pickup_list.py', '--apply'], 'pickup_list').returncode != 0
finally:
    os.remove(LK)
bad += run(['tools/pickup_cd_btn.py'], 'pickup_cd_btn').returncode != 0
bad += run(['tools/pickup_card_links.py', '--apply', '--lock', LK], 'pickup_card_links').returncode != 0
rc = run(['node', 'tools/gate_badge_render.js'], 'render').returncode
s = io.open('index.html', encoding='utf-8', newline='').read()
cr = s.count('\r\r\n')
out.write('CRCRLF %d\n' % cr)
EM = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
st = run(['git', 'status', '--porcelain', '--', 'pickup', 'tools/pickup_articles.json', 'tools/apply_pickup.py', 'index.html', D0], 'status').stdout
files = []
for l in st.splitlines():
    p = l[3:].strip().strip('"')
    ps = [p] if not p.endswith('/') else [x.replace('\\', '/') for x in glob.glob(p + '**', recursive=True) if os.path.isfile(x)]
    for f in ps:
        try:
            t = io.open(f, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        if f.endswith('.html') and f.startswith(('pickup', 'index')):
            hit = [m for m in EM.findall(t) if not m.endswith(('.png', '.jpg', '.webp', '.svg'))]
        else:
            hit = [m for m in EM.findall(t) if not m.endswith(('.png', '.jpg', '.webp', '.svg', '.py', '.md', '.json'))]
        if hit:
            out.write('✋ メールの形あり＝入れない %s %s\n' % (f, len(hit)))
            continue
        files.append(f)
out.write('入れる %d\n%s\n' % (len(files), '\n'.join(files)))
if rc == 0 and cr == 0 and bad == 0:
    io.open(D0 + 'publish3_msg.txt', 'w', encoding='utf-8').write(
        '12/12 昼（commit だけ・昼 13:33 の push で公開）：すちこ「3本の記事OK」＝記事3本＝pickup/a/odawara.html（よしもとお笑いライブin小田原2027 R9年 2/12・一般 12/13 10:00）・harada.html（原田真二 50th Anniversary Live Tour 大久保 R9年 3/13・一般 12/16 10:00）・fuyumi.html（坂本冬美 川口 R9年 3/18 ほか・一般 12/16・北海道 12/17）＝独立FC 🔴1🟠5🟡5 を直した版\n'
        '→ 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    c = run(['tmp/x1112/commit.py', D0 + 'publish3_msg.txt'] + files, 'commit')
    out.write('commit rc=%d\n' % c.returncode)
else:
    out.write('🚨 止めた rc=%d cr=%d bad=%d\n' % (rc, cr, bad))
out.close()
print('ok')
