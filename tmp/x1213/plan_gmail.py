# -*- coding: utf-8 -*-
# plan.md に 20:03 の Gmail の見回り（12/13）を1行足す
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
key = '- ✅ 18:47 予約の照合（12/13）＝'
assert s.count(key) == 1
nl = '\r\n' if '\r\n' in s else '\n'
line = '- ✅ 20:03 Gmail の見回り（12/13）＝お問い合わせのフォームの回答0・売り場や事業者の返事0（カードの利用通知・TikTok の通知・メルマガだけ＝返事は要らない）' + nl
s = s.replace(key, line + key, 1)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
