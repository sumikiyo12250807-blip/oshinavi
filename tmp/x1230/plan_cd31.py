# plan.md の見出しの下に1行・記録の文を作る
import io, os
os.chdir('C:/Users/user/oshinavi')
with io.open('plan.md', encoding='utf-8', newline='') as f: s = f.read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
line = ('- 🌙 ✅ 12/31 5:17 見回り＝夜通しは止まっていない（ぴあ全体の締切は 4:34 に済み＝朝の便でもう一度やらない・いま night_more30 の段・残り night_fany30 → overnight_1230 → pref30n）・カード 19,402・新着 1,151（はじめ 1,141 から +10）・鍵の置き忘れなし '
        '▶ 💿 CD のボタンを 108枚に足した（63組・商品名とカードの公演を読んで本人のCDと確かめた分だけ・cd_ok31.py → cd_fill.py apply・画面0）'
        '／40組は付けていない（同じ言葉なだけ・ほかの人のCD・DaisyCall／GOODWARP／Sadie／CHIC は同じ組と言い切れない）'
        '／CD さがしは 3:53 に5回続けて読めずに止まった（320組まで・続きは別の日の昼に cd_fill.py probe）'
        ' ▶ 朝に見る＝tmp/x1230/rest30_all_apply.txt の「止まった 45」（ぴあの締切を安全弁で書かなかったカード）')
i = s.index('\n') + 1
if line[:40] not in s:
    with io.open('plan.md', 'w', encoding='utf-8', newline='') as f: f.write(s[:i] + line + nl + s[i:])
with io.open('tmp/x1230/msg_j.txt', encoding='utf-8') as f: tail = f.read().split('\n', 1)[1]
with io.open('tmp/x1230/msg_cd31.txt', 'w', encoding='utf-8') as f:
    f.write('12/31 夜中（commit だけ・公開は昼の push）：CD のボタンを 108枚に足した（63組・Amazon の商品名を読んで本人のCDと確かめた分だけ）→ 画面の番人 描画失敗0\n' + tail)
