# 12/29 22時：今日発売（startDate=今日）の枠を売り場を問わず全部出す（締切つきも）
import sys, json, re
sys.path.insert(0, 'tools')
import compact_events as C
E = C.locate(open('index.html', encoding='utf-8', newline='').read())[2]
for e in E:
    for t in e.get('tickets') or []:
        if not t.get('soldout') and (t.get('startDate') == '2026-12-29' or re.search(r'(?<!\d)12/29 \d+:\d\d発売', t.get('type') or '')):
            print(e['id'], e.get('genre'), (e.get('name') or '')[:30], '|', t.get('type'), '|', t.get('startDate'), t.get('date'), '|', t.get('url') or 'リンク ' + json.dumps(e.get('links')))
