# -*- coding: utf-8 -*-
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
ids = [int(x) for x in sys.argv[1:]]
o = io.open('C:/Users/user/oshinavi/tmp/x1203/spot/dump1.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in ids:
        o.write(json.dumps(e, ensure_ascii=False, indent=1) + '\n\n')
o.close()
print('ok')
