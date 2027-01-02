# plan.md に、名前のページがない371組の分と夜に聞く1件を書く（1回だけ）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('- 💗 1/2 夕 すちこ「ぜんぶに'); L = [
 '- 🚨▶ 1/3 0:30〜の夜通しに入れる（20:17 の支度で写す）：`python -X utf8 tmp/x0102/cast_night.py`（鍵の外で・ぴあの道具と同時に回さない）→ compact_events --apply（鍵の中）→ 画面の番人 → commit。わけ＝公演名と名前が同じカードで、売り場の出演者の欄とまだ照らし合わせていない 371組525枚（Ado・玉置浩二・DIR EN GREY・鈴木雅之・高橋優ほか）に名前のページもマイ推しもない（only_title_source）。一覧 tmp/x0102/ox/names_C.txt。照らし合わせても残った組だけ公式 X を調べる',
 '- 🔎 1/2 18時ごろ〜 別の係が公式 X を調べ中＝217名（tmp/x0102/ox/names_A・B → ox_A.json・ox_B.json・19:25 まで）。表は build_artist_pages が自分で読む',
 '- ❓ 夜に聞くリスト⑫：人の名前ではない公演（サンリオピューロランド・展覧会など）に「公演そのものをマイ推しに入れるボタン」を付けるか']
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s[:i] + nl.join(L) + nl + s[i:])
io.open('tmp/x0102/msg_cast.txt', 'w', encoding='utf-8').write('1/2（commit だけ）：名前のページがない371組を夜に照らし合わせる道具と控え\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE\n')
print('ok')
