# -*- coding: utf-8 -*-
# 12/4 抜き打ちの🟠5件のいまのカードを書き出す
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
out = {i: by[i] for i in (51668, 47117, 55580, 42827, 7996)}
json.dump(out, io.open('C:/Users/user/oshinavi/tmp/x1204/spot/dump.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
