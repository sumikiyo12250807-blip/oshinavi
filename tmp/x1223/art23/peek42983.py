# -*- coding: utf-8 -*-
import io, json
for l in io.open('C:/Users/user/oshinavi/tmp/x1223/art23/dump.txt', encoding='utf-8'):
    if l.startswith('{"id": 42983'):
        e = json.loads(l)
        io.open('C:/Users/user/oshinavi/tmp/x1223/art23/peek42983.txt', 'w', encoding='utf-8').write(json.dumps(e, ensure_ascii=False, indent=1))
