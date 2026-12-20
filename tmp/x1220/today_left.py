# -*- coding: utf-8 -*-
# 12/20 昼：発売時刻を過ぎたのに締切の無い21枠のカードの売り場URLを書き出す（係に渡す）
import io, sys, json, re
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
ids = [int(x) for x in re.findall(r'id=(\d+)', io.open(R + 'tmp/x1220/noon20_gate_today.txt', encoding='utf-8').read())]
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
out = []
for i in ids:
    e = E[i]
    l = e.get('links') or {}
    out.append({'id': i, 'name': e.get('name'), 'url': l.get('pia') or l.get('eplus'),
                'slots': [t['type'] for t in e.get('tickets') or [] if (t.get('startDate') == '2026-12-20' or '12/20 10:00発売' in (t.get('type') or ''))]})
json.dump(out, io.open(R + 'tmp/x1220/today_left.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out))
