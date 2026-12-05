# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
k = s.find(nl + '- ⚠️ 15:31 昼の便 noon05')
assert k > 0
add = (nl + '- 😴 21:xx すちこ就寝（「今日は疲れ切ってる」）＝お疲れ様の質問は明日の夜へ・12/9 の動画は夜のうちに作って朝に見せる（ハワイアン 3コマまで OK＝Downloads/hula_f2b・f3_1209.png／ランウェイ 1コマ目 runway_f1_1209.png はもや 8.3% で描き直し中→2〜4コマ目）'
       + nl + '- ✅ 20:03 Gmail の見回り（2日分）＝お問い合わせ・事業者の返事なし（Netlify の支払い・TikTok・カードの通知だけ）／20:47 TikTok＝12/7・12/8 は予約済み・12/9 は作り中で渡すもの無し')
s = s[:k] + add + s[k:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
