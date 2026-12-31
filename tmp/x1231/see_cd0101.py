# -*- coding: utf-8 -*-
import io, json, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
J = json.load(io.open('tmp/amazon_cd_probe.json', encoding='utf-8'))
for e in E:
    if e.get('artist') in ('千住真理子', 'ミスイ'):
        print(e['id'], e['artist'], '|', e['name'][:90], '|', e['genre'], e.get('verified'), e.get('date'), 'CDボタン' if (e.get('links') or {}).get('amazon') else 'ボタンなし', '|', (e.get('venue') or '')[:40])
    elif 'ミスイ' in json.dumps(e, ensure_ascii=False):
        print('  ほか', e['id'], e['artist'][:80], '|', e['name'][:60], e['genre'])
print([(k, v.get('ok'), v['on']) for k, v in J.items() if v.get('ok')][-3:])
print('CDありで印なし', [(v['name'], v['on'], v['ex'][:70]) for v in J.values() if v['n'] and 'ok' not in v])
