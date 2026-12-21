# -*- coding: utf-8 -*-
# 12/22 X 4本：独立FC 🔴0🟠1🟡 の直し
#  mat03 予告の REIRIE（12/23 公演の当日券だけ・4都市に読める）を外す／予告の件数をチケットで数えた形に／チョコプラ×シソンヌは抽選
import io
X = 'C:/Users/user/oshinavi/tmp/x1221/x/post/'
def fix(f, pairs):
    t = io.open(X + f, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (f, a)
        t = t.replace(a, b)
    io.open(X + f, 'w', encoding='utf-8').write(t)
# mat03：12/23 の「30件以上」→「20件以上」、12/24 の「20件以上」→「十数件」（先に 12/24 を直してから 12/23）
t = io.open(X + 'mat03.txt', encoding='utf-8').read()
assert t.count('00:05 REIRIE／大阪・福岡・宮城・東京\n') == 1 and t.count('他にも30件以上あるわ') == 1 and t.count('他にも20件以上あるわ') == 1
t = t.replace('00:05 REIRIE／大阪・福岡・宮城・東京\n', '').replace('他にも20件以上あるわ', '他にも十数件あるわ').replace('他にも30件以上あるわ', '他にも20件以上あるわ')
io.open(X + 'mat03.txt', 'w', encoding='utf-8').write(t)
fix('mat01.txt', [('他にも10件近くあるわ', '他にも数件あるわ')])
fix('mat02.txt', [('10:00 チョコレートプラネット／シソンヌ／東京', '10:00 チョコレートプラネット／シソンヌ／東京（抽選）')])
print('ok')
