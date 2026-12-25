# -*- coding: utf-8 -*-
# 独立の確かめ（fc_sns1229.md 🔴1・🟠2・🟡1）の直し
import io
X = 'C:/Users/user/oshinavi/tmp/x1225/vid/'
def ed(p, reps):
    s = io.open(X + p, encoding='utf-8').read()
    for a, b, n in reps:
        assert s.count(a) == n, (p, s.count(a), a)
        s = s.replace(a, b)
    with io.open(X + p, 'w', encoding='utf-8') as f:
        f.write(s)
ed('sns_1229.txt', [
    ('28日から29日に日付が変わる0時、朝11時、お昼12時、夜7時からの発売と先行を字幕で流してるわ。NMB48 は FANY ID プレミアムメンバーの抽選先行よ。',
     '朝11時とお昼12時の先行、夜7時から10時半の発売を字幕で流してるわ。NMB48 は FANY ID メンバーの抽選先行（プレミアムメンバーの枠もあるわ）。日付が変わる0時の Dressing は、ファンクラブのプランの予約よ。', 2)])
for p in ('mk_thumb1229.py', 'thumb1229.py'):
    ed(p, [('朝11時・昼12時・夜の発売', '朝11時・昼12時の先行、夜の発売', 1)])
