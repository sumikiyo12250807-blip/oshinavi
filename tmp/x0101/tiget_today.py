# 今日発売で「発売〜」の形のままの TIGET のカードの id を出す（読むだけ）
import sys, re
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(open('index.html', encoding='utf-8', newline='').read())
ids = []
for e in E:
    for t in e.get('tickets') or []:
        u = t.get('url') or str(e.get('links'))
        if 'tiget' in u and t.get('startDate') == '2027-01-01' and not t.get('soldout') and re.search(r'\d:\d\d発売', t.get('type') or ''):
            print(e['id'], e['name'][:30], '|', t['type'], '|', t['date']); ids.append(e['id'])
print(','.join(str(i) for i in sorted(set(ids))))
