# 確かめ直しの🟡2件（係が示した元の記事どおりの言い方・並びの入れかえだけ）→ 確認ページ → plan.md → commit
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1231/art31/'; p = D + 'kebabs.md'
print(subprocess.run([sys.executable, '-X', 'utf8', D + 'mk_page.py'], capture_output=True, text=True, encoding='utf-8').stdout)
q = 'plan.md'; L = io.open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in L else '\n'
o = '（10:2x 書き手の係が動作中・10:07 の目覚ましでもう一度出さない）'; assert o in L
L = L.replace(o, '（✅ 本文・独立の確かめ 🔴2🟠5 を直した・確かめ直し 誤り0・全文をチャットに出した＝❓すちこの OK 待ち → OK なら python -X utf8 tmp/x1231/art31/publish3.py・もう一度書かない）', 1)
io.open(q, 'w', encoding='utf-8', newline='').write(L)
io.open(D + 'msg_art.txt', 'w', encoding='utf-8').write('''12/31（commit だけ・記事はまだ載せていない）：今日の記事3本の下書き＝ジョーカー・ゲームⅣ・THE KEBABS 寄集・SHAKALABBITS GRAVITY=（独立の確かめと確かめ直しを通した・すちこの OK 待ち）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
import re
F = [D + f for f in os.listdir(D) if not re.match(r'raw_|fc_.*\.txt|chrome_text', f)]
mail = [f for f in F if re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', io.open(f, encoding='utf-8', errors='replace').read().replace('noreply@anthropic.com', ''))]; print('メールアドレスのある物', mail)
F = [f for f in F if f not in mail]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_art.txt', 'plan.md'] + F, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stderr[-300:])
