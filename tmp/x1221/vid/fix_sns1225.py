# -*- coding: utf-8 -*-
# 12/25 SNS の文：独立FC 🔴0🟠0🟡 の直し＝インスタの # 行に #三遊亭兼好／J-POP の12時・18時は先行と書く
#  （YouTube タイトルは名前5つ＋#oshinavi＝6つまでの決まりなので兼好は入れない・# 行の #oshinavi は sns_page1225 が頭に足す）
import io
p = 'C:/Users/user/oshinavi/tmp/x1221/vid/sns_1225.txt'
t = io.open(p, encoding='utf-8').read()
a = '#古今亭菊志ん #林家つる子 #桂吉の丞 #桂米團治 #隅田川馬石 #お笑い #チケット発売日 #推し活'
assert t.count(a) == 1
t = t.replace(a, '#古今亭菊志ん #林家つる子 #桂吉の丞 #桂米團治 #三遊亭兼好 #隅田川馬石 #お笑い #チケット発売日 #推し活')
b = '朝10時・お昼12時・夕方6時の発売を字幕で流してるわ。'
assert t.count(b) == 2
t = t.replace(b, '朝10時の発売と、お昼12時・夕方6時の先行を字幕で流してるわ。')
io.open(p, 'w', encoding='utf-8').write(t)
print('ok')
