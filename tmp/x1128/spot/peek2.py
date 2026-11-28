# -*- coding: utf-8 -*-
import io, json
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/peek2.txt', 'w', encoding='utf-8')
W = (44232, 52716, 53835, 3542, 41825, 25248, 45450)
for e in json.load(io.open('C:/Users/user/oshinavi/tmp/x1128/spot/sample_2.json', encoding='utf-8')):
    if e['id'] in W:
        out.write(json.dumps(e, ensure_ascii=False) + '\n\n')
out.close()
