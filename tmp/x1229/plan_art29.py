# plan.md：記事3本の行を今の状態に・こくちーずプロの気づきを足す
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
L = s.split(nl); i = next(k for k, l in enumerate(L) if l.startswith('- 📖 12/29 今日の記事3本'))
L[i] = ('- 📖 12/29 今日の記事3本＝フラワーカンパニーズ（flowercompanyz）・LISANI!TOKYO 2027（lisani2027）・有村竜太朗（arimura）＝tmp/x1229/art29 ✅ 本文・独立の確かめ（🔴1🟠1 を直した）・確かめ直し（誤り0）済み・10:4x に全文をチャットに出した・確認ページ https://claude.ai/artifact/P7GQXDG7jQkphrfKRB3dEt '
        '▶ すちこの OK 待ち（OK が出たら publish3.py を 12/28 から写して組みこむ＝10:07 の目覚ましは済み・もう一度書かない）')
L.insert(i + 1, '- 🔎 12/29 10:3x 見つけた＝こくちーずプロ（講演会・12/2 すちこ OK）は1件も自動で入っていない＝夜の鎖の最後で毎晩「06:10 を過ぎた」と飛ばされる（12/13〜12/29）＋画面の linkDefs に kokuchpro のボタンが無く、12/12 は候補80件で止まった ▶ ①ボタンを足す（CoRich の 12/2 の形・btn2_corich.png の作り方）②夜の鎖で順番を前に ③平日の昼か 0:30〜に集める（名前6000人×3秒＝約5時間・小分けに）')
io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L))
io.open('C:/Users/user/oshinavi/tmp/x1229/msg_art29b.txt', 'w', encoding='utf-8').write('12/29（commit だけ）：今日の記事3本の本文（独立の確かめ済み・すちこの OK 待ち）・こくちーずプロが入っていない原因を予定表に\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
