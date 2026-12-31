# -*- coding: utf-8 -*-
# 千住真理子＝商品名「MARIKO plays MOZART(SHM-CD) 千住真理子 、 山洞智」で本人の CD → ok を付ける
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'tmp/amazon_cd_probe.json'
J = json.load(io.open(P, encoding='utf-8'))
J['千住真理子']['ok'] = True
out = json.dumps(J, ensure_ascii=False, indent=0)
f = io.open(P, 'w', encoding='utf-8'); f.write(out); f.close()
print('ok', sum(1 for v in J.values() if v.get('ok')))
io.open('tmp/x1231/msg_0517.txt', 'w', encoding='utf-8').write('''1/1 5:17 見回り（commit だけ・公開は 1/1 昼の push）：千住真理子 3枚に CD のボタン・夜中のぴあ全体の締切の直し（11枚）を売り場と照合して確かめた記録

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('\n') + 1
add = ['- 🌙 ✅ 1/1 5:2x 見回り＝鎖は動いている（4:43 から売り場7つと CoRich・いまチケットペイの所。残り＝FANY → e+ → 県）。新着は tickebo の 74858 高嶋ちさ子が1件ふえて 74847〜74858 の12件',
 '  - 買える枠0の取り直し＝114枚のうち97枚を見て直す分なし・見ていない 17枚（FANY・公式サイト）',
 '  - ぴあ全体の締切は済み（**朝の便で二度やらない**）＝rc=1 は Wリーグ3枚（23588・23591・23593）の枠の名前に大会名が足されて「枠が消えた」と鳴っただけ。直し11枚は次の tickebo の commit 4f02ebfcc47e に混ざって入った → 1枚ずつ見て10枚をぴあと照合＝一致10・不一致0（枠の締切まで照合できたのは 41/52）。68534 は中身の差なし',
 '  - CD＝千住真理子 3枚（21段の 55578・55579・55581）にボタン。ミスイ（21358・73668）は3組の盤しか見えていない＝印なしで残した',
 '  - 二重の枠 0・画面の描画失敗0・A違反0']
s = s[:i] + nl.join(x.replace('（21段の ', '（') for x in add) + nl + s[i:]
f = io.open('plan.md', 'w', encoding='utf-8', newline=''); f.write(s); f.close()
