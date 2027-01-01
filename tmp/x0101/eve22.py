# 今日 20:00〜23:59 に発売の枠を全部出す（読むだけ）
import sys, re
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(open('index.html', encoding='utf-8', newline='').read()); ids = {}
for e in E:
    for t in e.get('tickets') or []:
        m = re.search(r'(\d{1,2}):(\d{2})発売', t.get('type') or '')
        if t.get('startDate') != '2027-01-01' or not m or int(m[1]) < 20: continue
        u = t.get('url') or str(e.get('links') or e.get('url'))
        v = next((k for k in ('pia.jp', 'eplus', 'tiget', 'fany', 'ticketdive', 'livepocket', 'zaiko', 'rakuten') if k in u), u[:40])
        ids.setdefault((v, int(m[1])), set()).add(e['id'])
        print(m[0][:5], v, e['id'], e['name'][:20], '|', t['type'][-50:], '| date', t.get('date'), {k: t[k] for k in ('soldout', 'saleEndUnknown', 'saleUntilSoldOut', 'saleEnded') if t.get(k)})
for k in sorted(ids): print(k, ','.join(map(str, sorted(ids[k]))))
