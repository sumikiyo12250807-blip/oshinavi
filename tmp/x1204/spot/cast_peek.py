# -*- coding: utf-8 -*-
# FANY の番人に足した「出演者が売り場にいない」の分だけ抜き出す
import io
s = io.open('C:/Users/user/oshinavi/tmp/gate_fany_report.txt', encoding='utf-8').read()
i = s.find('カードにいて売り場の出演者にいない名前')
j = s.find('=== 一覧から落ちたイベント', i)
io.open('C:/Users/user/oshinavi/tmp/x1204/spot/cast_peek.txt', 'w', encoding='utf-8').write(s[i:j])
print('ok')
