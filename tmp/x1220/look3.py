# -*- coding: utf-8 -*-
# 昼に残した3件の今の枠を見る
import io, sys, json
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
for i in (61380, 61802, 68534):
    e = E[i]
    print(i, e['name'], json.dumps(e.get('links'), ensure_ascii=False))
    for t in e['tickets']:
        print('   ', t.get('type'), t.get('date'), t.get('startDate'), 'SOLD' if t.get('soldout') else '', t.get('url') or '')
