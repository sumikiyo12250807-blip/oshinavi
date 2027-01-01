# -*- coding: utf-8 -*-
# すちこの OK のあと＝記事3本を pickup/a/ に組み、台帳 → pickup_list --apply（鍵の中）
#  → CD・宿のボタン → カードの記事ボタン → 画面の番人 → commit（昼の push で公開）＝tmp/x1221/art21/publish3.py の形
import glob, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D0 = 'tmp/x0101/art01/'
out = io.open(D0 + 'publish3.txt', 'w', encoding='utf-8')
def run(a, tag):
    r = subprocess.run(a if a[0] in ('node', 'git') else [sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('%s rc=%d\n%s\n%s\n' % (tag, r.returncode, r.stdout[-2000:], r.stderr[-800:])); out.flush()
    return r
A = [
 ('saruwaka2702', 'saruwaka', '猿若祭', 'R9年 2/2(火)〜2/26(金) 東京 歌舞伎座', '72923'),
 ('sakanaction2706', 'sakana', 'サカナクション', 'R9年 5/22(土)〜6/13(日) 北海道・大阪・東京 全5公演', '74503'),
 ('karashimanagai2705', 'karanaga', 'Best Friends Forever', 'R9年 4/10(土)〜5/28(金) 大阪・埼玉・神奈川 全3公演', '45563'),
]
bad = 0
for slug, md, q, shows, w in A:
    if os.path.exists('pickup/a/%s.html' % slug):
        continue
    r = run(['tools/pickup_article.py', D0 + md + '.md', slug, '--q', q, '--shows-head', '発売になる公演', '--shows', shows, '--watch', w], slug)
    bad += r.returncode != 0 or not os.path.exists('pickup/a/%s.html' % slug)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pickup_0101'); os.close(fd); break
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
st = run(['git', 'status', '--porcelain', '--', 'pickup', 'tools/pickup_articles.json', 'tools/apply_pickup.py', 'index.html', D0, 'tmp/x0101/art01/publish3.txt'], 'status').stdout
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
        '（commit・公開は次の push）：すちこの OK＝記事3本＝猿若祭二月大歌舞伎・サカナクション “二十”・辛島美登里＆永井真理子（独立の確かめを通した版）／描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
    c = run(['tmp/x1112/commit.py', D0 + 'publish3_msg.txt'] + files, 'commit')
    out.write('commit rc=%d\n' % c.returncode)
else:
    out.write('🚨 止めた rc=%d cr=%d bad=%d\n' % (rc, cr, bad))
out.close()
print('ok')
