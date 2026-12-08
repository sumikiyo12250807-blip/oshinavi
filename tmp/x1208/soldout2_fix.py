# -*- coding: utf-8 -*-
# mark_soldout --apply が index.html を広げて書いた（43146行→800210行）ので控えから戻し、2枠だけ印を足す
import re, shutil
P = 'C:/Users/user/oshinavi/index.html'
B = 'C:/Users/user/oshinavi/index.html.bak_1208_soldout'
shutil.copyfile(P, 'C:/Users/user/oshinavi/tmp/x1208/index_widened_1208.html')
b = open(B, 'rb').read()
for i in (b'57166', b'62025'):
    m = re.search(rb'\{"id":' + i + rb',.*?\r\n', b)
    rec = m.group(0)
    old = b'"date":"2026-12-08","startDate":"2026-12-08"}'
    assert rec.count(old) == 1, (i, rec.count(old))
    new = rec.replace(old, b'"date":"2026-12-08","startDate":"2026-12-08","soldout":true,"soldoutSince":"2026-12-08"}')
    b = b[:m.start()] + new + b[m.end():]
    print(i.decode(), 'ok')
open(P, 'wb').write(b)
print('lines', b.count(b'\n'), 'bytes', len(b))
