# -*- coding: utf-8 -*-
import io, json
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/peek.txt', 'w', encoding='utf-8')
for g in (1, 2):
    for e in json.load(io.open('C:/Users/user/oshinavi/tmp/x1128/spot/sample_%d.json' % g, encoding='utf-8')):
        if e['id'] in (4362, 4332, 43316, 42995):
            out.write(json.dumps(e, ensure_ascii=False, indent=1) + '\n')
out.close()
