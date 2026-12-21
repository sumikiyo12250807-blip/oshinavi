# -*- coding: utf-8 -*-
# 12/21 独立FC 🟠の直し（記事の文だけ・登録の抜けは昼の便）
import io
D = 'C:/Users/user/oshinavi/tmp/x1221/art21/'
def fix(f, a, b):
    s = io.open(D + f, encoding='utf-8').read()
    assert s.count(a) == 1, (f, a)
    io.open(D + f, 'w', encoding='utf-8').write(s.replace(a, b))
fix('julie.md', 'ニュースの結びの言葉は、「2027年もとどまることを知らないジュリーの快進撃をぜひ目撃してほしい。」よ。',
    'ニュースは、「2027年もとどまることを知らないジュリーの快進撃をぜひ目撃してほしい。」とも書いているわ。')
fix('godiego.md', '主催の民音の公演案内は、', '民音の公演案内は、')
fix('lynch.md', 'イープラスの案内では、どの会場も開場16:15・開演17:00よ。\n',
    'イープラスの案内では、どの会場も開場16:15・開演17:00よ。\n㊟開場・開演の時間は会場で違う案内もあるから、申し込む前に売り場で確かめてね。\n')
print('ok')
