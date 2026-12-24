# -*- coding: utf-8 -*-
p = 'C:/Users/user/oshinavi/tmp/x1224/vid/motion1228.md'
s = open(p, encoding='utf-8', newline='').read().rstrip()
s += '''
✅ 07:3x J-POP の舞台を先に組んだ＝stage_moon1228.py・背景 matome1228p/mk_bg_moon.py → bg_moon.mp4・組み立て tmp/x1225/vid/mk_p1228.py（`try`＝ない絵は元の絵で仮埋め）→ render1228p.py。止め絵12枚を見て OK
  新しい見せ方＝切り替えは月のかけらが斜めに降る／県を歌うと切符が光る／「かけらを返せば」で切符が月へ飛んで月がまんまるに
  ▶ 残りの絵21枚がそろったら：`python -X utf8 tmp/x1225/vid/mk_p1228.py` → `python -X utf8 tmp/video/render1228p.py p board`（裏）→ 目で見て送る
  🔧 行の道具が「R9年」を県と読んでいた3行（777Lee・selfish・フューチャーサイダー）を直した（rows1228.py・rows1229.py＝県がわからない時は空）。投票ページの行は動画に出さない
'''
open(p, 'w', encoding='utf-8', newline='').write(s)
open('C:/Users/user/oshinavi/tmp/x1225/msg_0730.txt', 'w', encoding='utf-8').write('''12/25 朝（commit だけ）：12/28 J-POP まとめ動画の舞台（欠けた月が満ちる）・行の道具が R9年 を県と読んでいたのを直した

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg
''')
print('ok')
