# -*- coding: utf-8 -*-
# plan.md の「⏰ 13:37 昼の便」の行の上に、昼の便の結果を1行
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
k = s.find(nl + '- ⏰ 13:37 昼の便')
assert k > 0
add = (nl + '- ⚠️ 15:31 昼の便 noon05＝ぴあ今日発売の締切・e+ reconcile --third→fix まで済み（commit 2本・消えた0・描画失敗0）→ **ぴあの見直し（組 12/5）の途中でメモリ不足で止められた**（index.html は HEAD と同じ・鍵なし）＝17時を過ぎたので今日は回さない・明日の昼に今日の組も足す'
       + nl + '- ✅ 19:0x 今日発売の番人 26枠 → ぴあのページを読んで（gate_today_peek）係が決めた → 売り切れの印 23・締切 2（27049・58999）・commit（fix_today05）▶ 残り＝36751 蝶の如し 山形（ぴあに行が無い＝消す候補か・夜に売り場を見る）・18:00 発売の 61330 XlamV 2枠・64192 ディーン・フジオカ＝夜の便のぴあ今日発売で／同じぴあの枠が2枚のカード＝3117↔20348 佐野元春・56984↔61362 VULFPECK（夜の push 前の同じカード点検で）')
s = s[:k] + add + s[k:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
