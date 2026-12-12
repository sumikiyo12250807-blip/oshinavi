# -*- coding: utf-8 -*-
# カードの中身を表示する（読むだけ）。python tmp/x1212/show_ids.py 40699,40639
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
out = io.open('tmp/x1212/show_ids.txt', 'w', encoding='utf-8')
ids = set(int(i) for i in sys.argv[1].split(','))
for e in C.load(s):
    if e.get('id') in ids:
        out.write(json.dumps(e, ensure_ascii=False, indent=1) + '\n\n')
out.close()
print('ok')
