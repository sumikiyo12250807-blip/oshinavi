# plan.md の見出しのすぐ下に、今日の記事3本の行を足す
import io
p = 'C:/Users/user/oshinavi/plan.md'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
i = t.index(nl) + len(nl)
L = '- 📖 12/30 今日の記事3本＝いきづらい部! 3rd LIVE（ikizulive）・春畑道哉（haruhata）・爆生!!お笑い（bakusho）＝tmp/x1230/art30（10:2x 書き手の係が動作中・10:07 の目覚ましでもう一度出さない）▶ 次＝独立の確かめ（fc_brief.md）→ 直し → 確かめ直し → 本文を全文チャットへ・確認ページ・PushNotification → すちこの OK → 組みこみ ▶ 12/29 の記事3本（フラカン・LISANI!・有村竜太朗）は OK 待ちのまま・publish3.py は回していない'
assert L not in t
t = t[:i] + L + nl + t[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('ok')
