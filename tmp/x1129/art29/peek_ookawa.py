# -*- coding: utf-8 -*-
# 代わりの候補：大川音楽祭（57063）・島根スサノオマジック（B.LEAGUE）・フィルハーモニックアンサンブル管弦楽団（55754）の登録を見る
import io, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
for e in E:
    n = (e.get('name') or '') + (e.get('artist') or '')
    if '大川音楽祭' in n or e['id'] in (55754,) or ('島根スサノオマジック' in n and (e.get('date') or '') >= '2027-01-01'):
        print('==', e['id'], e.get('name')[:60], '|', (e.get('artist') or '')[:80], '|', e.get('dateLabel', '')[:60], '|', e.get('venue'))
        for t in e['tickets']:
            print('    ', t.get('type'), '|', t.get('date'), t.get('startDate'), '|', (t.get('url') or '')[:70])
