# plan.md：試し動画2本を送った・Gemini の日替わりは済み／お笑いの絵の切り替わりの重なりを短く
p = 'C:/Users/user/oshinavi/plan.md'; s = open(p, encoding='utf-8', newline='').read()
a = '▶ 試し動画を作っている（tmp/x1228/vid/trial0101.py o／p → matome0101?/trial.mp4）→ すちこに送る → OK で書き出し'
assert s.count(a) == 1
s = s.replace(a, '✅試し動画2本を送った（12/28 10時すぎ・matome0101o・p/trial.mp4）＝❓歌と字幕のタイミングと OK 待ち ▶ 送ったあとに直した＝絵の切り替わりの重なりを短く（人が2人に見えた・書き出しで効く）▶ OK で書き出し')
k = '- 🎬 12/28 1/1 発売のまとめ2本＝'; assert s.count(k) == 1
s = s.replace(k, '- ✅ 12/28 Gemini の日替わり（月曜 J-POP）＝足した分なし（HAWAIIAN6・海宝直人・ぶいすぽっ! は載っている／谷山浩子・朝倉さや 宮城は 12/27 で終わり／仙台Rensa 1/8〜9 は公演名がなく、会場の公式の予定表は見られていない）・12/29 9:13 の分は入れた\n' + k)
open(p, 'w', encoding='utf-8', newline='').write(s)
p = 'C:/Users/user/oshinavi/tmp/video/stage_shin0101.py'; s = open(p, encoding='utf-8').read()
a = "if j > 0 and f_ < .26 and ns[j] != ns[j - 1]: cur = Image.blend(_viewS1(ns[j - 1], kind, u, t), cur, _ease(f_ / .26))"
assert s.count(a) == 1; s = s.replace(a, a.replace('.26', '.12')); open(p, 'w', encoding='utf-8').write(s); print('ok')
