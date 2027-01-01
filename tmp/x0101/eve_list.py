# 今日 14:00〜19:45 に発売になった枠のうち、締切がまだ入っていない物（読むだけ）
import sys, re
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, collections
E = C.load(open('index.html', encoding='utf-8', newline='').read()); T = '2027-01-01'; c = collections.Counter()
for e in E:
    for t in e.get('tickets') or []:
        m = re.search(r'(\d{1,2}):(\d{2})発売', t.get('type') or '')
        if t.get('startDate') != T or t.get('soldout') or not m: continue
        h = int(m[1]); u = t.get('url') or str(e.get('links')); v = next((k for k in ('pia.jp', 'eplus', 'tiget', 'fany', 'ticketdive', 'livepocket', 'zaiko', 'rakuten') if k in u), u[:40])
        need = (t.get('date') == T or t['type'].endswith('発売')) and not t.get('saleEndUnknown') and not t.get('saleUntilSoldOut') and '〜' not in re.sub(r'^.*[）)]', '', t['type'])
        if v == 'tiget': need = True   # 1/1 夜：TIGET は発売前に「発売〜公演日」と書いてあり、発売後に本当の締切（前日など）が出る＝「発売〜」が残っていれば取り直す
        c[(h, v,'締切なし' if need else '締切あり')] += 1
        if need and 12 <= h: print(e['id'], e['name'][:28], '|', t['type'][:70], '|', v, '| 新着' if e.get('genre') == 'new' else '')
print(sorted(c.items()))
