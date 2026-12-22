# -*- coding: utf-8 -*-
# 12/22 すちこ「3本OK」＝記事3本（寺中友将・漫才のDENDO・MORISAKI WIN CLASSICS）を pickup/a/ に組み、台帳 → pickup_list --apply（鍵の中）
#  → CD・宿のボタン → カードの記事ボタン → 画面の番人 → commit（昼の push で公開）＝tmp/x1221/art21/publish3.py の形
import glob, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D0 = 'tmp/x1222/art22/'
out = io.open(D0 + 'publish3.txt', 'w', encoding='utf-8')
def run(a, tag):
    r = subprocess.run(a if a[0] in ('node', 'git') else [sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('%s rc=%d\n%s\n%s\n' % (tag, r.returncode, r.stdout[-2000:], r.stderr[-800:])); out.flush()
    return r
A = [
 ('teranaka2702', 'teranaka', '寺中友将', 'R9年 2/7(日) 17:30 愛媛・松山Double-u Studio ／ 2/8(月) 岡山 ／ 2/18(木) 愛知 ／ 2/19(金) 和歌山 ／ 2/23(火・祝) 東京・mona records', '66877,66880,66883,66885,66888'),
 ('dendo2703', 'dendo', '漫才のDENDO', 'R9年 3/18(木) 14:00 ／ 18:30 東京・三越劇場', '69356,69357'),
 ('morisakiwin2704', 'morisakiwin', 'MORISAKI WIN', 'R9年 4/25(日) 16:00 大阪・新歌舞伎座', '64137'),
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
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pickup_1222'); os.close(fd); break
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
st = run(['git', 'status', '--porcelain', '--', 'pickup', 'tools/pickup_articles.json', 'tools/apply_pickup.py', 'index.html', D0, 'tmp/x1222/spot'], 'status').stdout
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
        '12/22（commit・昼の push で公開）：すちこ「3本OK」＝記事3本＝pickup/a/teranaka2702.html（寺中友将弾き語りツアー2027 一般先着 12/26 12:00）・dendo2703.html（中田カウス 漫才のDENDOin三越劇場 一般 12/26 10:00）・morisakiwin2704.html（MORISAKI WIN CLASSICS 大阪 最速先行 12/27 11:00）＝独立FC 🔴0🟠5 を直した版\n'
        '→ 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／描画失敗0。抜き打ちの直し（31194 売り切れの印・60819 県・出演者6件）も同じ commit\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48AGG9mtoS4tsThhw1\n')
    c = run(['tmp/x1112/commit.py', D0 + 'publish3_msg.txt'] + files, 'commit')
    out.write('commit rc=%d\n' % c.returncode)
else:
    out.write('🚨 止めた rc=%d cr=%d bad=%d\n' % (rc, cr, bad))
out.close()
print('ok')
