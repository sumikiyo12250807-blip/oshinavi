# -*- coding: utf-8 -*-
# チャッピーの指摘（Achaco!! FANY 23840 の先行2枠が「販売中」のまま）を確かめる＝index.html のそのカードを読むだけ
import io, re, json
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'index.html', encoding='utf-8').read()
o = io.open(R + 'tmp/x1209/look_23840.txt', 'w', encoding='utf-8')
for m in re.finditer(r'detail/23840', s):
    a = s.rfind('\n', 0, m.start())
    a2 = s.rfind('{id:', 0, m.start())
    a3 = s.rfind('"id":', 0, m.start())
    st = max(a2, a3)
    o.write('位置 %d\n' % m.start())
    o.write(s[st:st + 3000] + '\n\n----\n')
o.close()
