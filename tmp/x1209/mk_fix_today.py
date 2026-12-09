# -*- coding: utf-8 -*-
# x1205/fix_today05.py を 12/9 用に写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1205/fix_today05.py', encoding='utf-8').read()
s = s.replace('tmp/x1205/', 'tmp/x1209/').replace("T = '2026-12-05'", "T = '2026-12-09'").replace('fix_today05', 'fix_today09').replace("b'fix_today1205'", "b'fix_today1209'")
a = s.index("        '12/5 夜（commit だけ）"); b = s.index("\\n\\n'", a)
s = s[:a] + "        '12/9 昼（commit だけ・夜の push に乗る）：今日発売で締切の無いぴあの枠をぴあのページどおりに＝5枠とも一般発売が予定枚数終了＝売り切れの印＋ぴあの行の飛び先（36231・61835 舞台『ヘッダ・ガブラー』・45446 淡路人形座・55855 落語ドマーニ2027・64168 ヤーレンズと太福の演芸会）・描画失敗0・HEAD比べ 消えた0" + s[b:]
s = s.replace('session_01FQDm4CY8WnxaZo79rz8ENW', 'session_01FQDm48KJEd5Ez9uEb73YBD')
assert 'x1205' not in s and "T = '2026-12-09'" in s
io.open('C:/Users/user/oshinavi/tmp/x1209/fix_today09.py', 'w', encoding='utf-8').write(s)
print('ok')
