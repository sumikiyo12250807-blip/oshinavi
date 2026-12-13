# -*- coding: utf-8 -*-
# 独立FC 🟠：J-POP の18行のうち2行は投票ページ＝チケットの発売は16件 → 文と表紙を16件に
import io
P = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
for fn, pairs in (('sns_1217.txt', [('18件（先行も1件）', '16件（先行も1件）'), ('🌙18件よ', '🌙16件よ'), ('チケット18件を', 'チケット16件を')]),
                  ('thumb1217.py', [("'チケット18件'", "'チケット16件'")]),
                  ('sns_note1217.txt', [('1分45秒・18件', '1分45秒・16件')])):
    s = io.open(P + fn, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a)
        s = s.replace(a, b)
    assert '18件' not in s, fn
    io.open(P + fn, 'w', encoding='utf-8').write(s)
print('ok')
