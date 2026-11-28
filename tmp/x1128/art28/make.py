# -*- coding: utf-8 -*-
# 11/28 記事3本（すちこ「記事オッケーよ」）を pickup/a/ に組み、台帳に登録 → pickup_list --apply（鍵の中）→ CD・宿のボタン
#  → カードの記事ボタン（pickup_card_links --apply --lock）→ 画面の番人（x1125/art25/make.py の形）
#  🚨 commit はしない＝GitHub の前の版の作り直し（main の付け替え）が終わってから commit_art.py で入れる
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1128/art28/'
out = io.open(D + 'make.txt', 'w', encoding='utf-8')
def run(a, tag):
    r = subprocess.run(a if a[0] == 'node' else [sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('%s rc=%d\n%s\n%s\n' % (tag, r.returncode, r.stdout[-2000:], r.stderr[-800:])); out.flush()
    return r.returncode
FANY = '56909,56910,56912,56913,56914,56915,56916,56917,56919,56920,56922,56923,56924,56925,56927,56928,56930,56931,56932,56933,56935,56936,56937,56938,57147,57148,57149,57150,57152,57153'
A = [
 ('stardustrevue', 'スターダスト☆レビュー', 'R9年 3/28(日) 17:00 山梨・YCC県民文化ホール 大ホール 他', '55658,41833,23695,23696,47054,41834,41835'),
 ('kotobuki_kabuki', '壽 初春歌舞伎', 'R9年 1/9(土)〜1/24(日) 大阪・新歌舞伎座', '55768,43012,46030,' + FANY),
 ('omanzai', '銀シャリ', 'R9年 1/22(金) 19:00 京都・ロームシアター京都 サウスホール', '57394'),
]
for slug, q, shows, w in A:
    run(['tools/pickup_article.py', D + slug + '.md', slug, '--q', q, '--shows-head', '発売になる公演', '--shows', shows, '--watch', w], slug)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pickup_1128'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    run(['tools/pickup_list.py', '--apply'], 'pickup_list')
finally:
    os.remove(LK)
run(['tools/pickup_cd_btn.py'], 'pickup_cd_btn')
run(['tools/pickup_card_links.py', '--apply', '--lock', LK], 'pickup_card_links')
rc = run(['node', 'tools/gate_badge_render.js'], 'render')
s = io.open('index.html', encoding='utf-8', newline='').read()
out.write('CRCRLF %d\n' % s.count('\r\r\n'))
io.open(D + 'msg.txt', 'w', encoding='utf-8').write(
    '11/28（commit だけ・明日の朝の push で公開）：記事3本＝pickup/a/stardustrevue.html（スターダスト☆レビュー 45周年ツアー「星屑冒険王」山梨 R9年 3/28・ぴあ先行 11/30 11:00）・kotobuki_kabuki.html（壽 初春歌舞伎特別公演 新歌舞伎座 R9年 1/9〜1/24・一般 11/30 10:00）・omanzai.html（銀シャリ×ミキ「おまんざい」ロームシアター京都 R9年 1/22・FANY 11/29 10:00）'
    ' → 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／独立FC＝🔴0🟠1🟡5（直した）・すちこ「記事オッケーよ」\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
out.write('render rc=%d（commit はまだ）\n' % rc)
out.close()
print('ok', rc)
