# -*- coding: utf-8 -*-
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1210/fix_today10.py', encoding='utf-8').read()
s = s.replace('x1210', 'x1213').replace("'2026-12-10'", "'2026-12-13'").replace('fix_today1210', 'fix_today1213').replace('fix_today10', 'fix_today13')
a = s.index("        '12/10 夕")
b = s.index('\\n\\n', a)
s = s[:a] + "        '12/13 昼（commit だけ・夜の push に乗る）：今日発売の番人に出たぴあの8枠をぴあのページどおりに＝予定枚数終了の売り切れの印 4（8287 ずらかるやつら 追加席・53799 ネモフィラブルー・62073 西谷牧人・66534 関西ジュニアコンサート）／締切 4（62043 繁昌亭 〜2/12・64140 リクオ 3日間通し券 〜2/18・67218／67219 新日本フィル奏者 〜3/20）" + s[b:]
s = s.replace('session_01FQDm48KJEd5Ez9uEb73YBD', 'session_01FQDm4BVUFMCvS2hNE4DiF4')
assert 'x1210' not in s
io.open('C:/Users/user/oshinavi/tmp/x1213/fix_today13.py', 'w', encoding='utf-8').write(s)
print('ok')
