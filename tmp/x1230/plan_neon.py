import io
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; h, r = s.split(nl, 1)
a = '🎨✅ 12/30 すちこ「この感じでいいわ 売り場のボタンは下のままで」＝トップの見た目を「トリプルネオン」に変えた（index.html に入れた・公開は夜 19:45 の push で css/neon.css と img/neon_*.webp も一緒に出す）。色＝css/neon.css（元は tmp/x1230/design/themes/t.css・作る道具 apply_neon.py）・直したら ?v= を変える・戻す時は neon.css の <link> の1行を消す。確かめた＝携帯500/360・パソコン1280・絞って開いた時の着地（本物のブラウザ）・カードの描画失敗0 ▶ まだ＝出演者のページ・記事・お問い合わせ・アーティスト一覧は前の色のまま（同じ色にそろえる・出演者ページは「ホテルを上に」の見本 ⑨ の返事と一緒に）'
io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + '- ' + a + nl + r)
io.open('tmp/x1230/msg_neon.txt', 'w', encoding='utf-8').write('''12/30 夕（commit だけ・公開は夜の push）：トップの見た目を「トリプルネオン」に（すちこ OK・色は css/neon.css・検索が記事の上・売り場のボタンは大きな横長で下のまま）／FANY の売り切れ3件（69992・70019・71691）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
