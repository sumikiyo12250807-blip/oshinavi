# -*- coding: utf-8 -*-
import io, json
P = 'C:/Users/user/oshinavi/tmp/x1215/vid/readings.json'
R = json.load(io.open(P, encoding='utf-8'))
o = io.open('C:/Users/user/oshinavi/tmp/x1215/vid/add_read1219.txt', 'a', encoding='utf-8')
for k, v in {'布施明': 'ふせ あきら'}.items():
    if R.get(k):
        o.write('%s\tもとから %s\n' % (k, R[k]))
    else:
        R[k] = v
        o.write('%s\t足した %s\n' % (k, v))
io.open(P, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
