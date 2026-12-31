# -*- coding: utf-8 -*-
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
seen = set()
for l in io.open('C:/Users/user/.claude/projects/C--Users-user-oshinavi/2ef620bd-71e2-450b-aa22-5f861be6842e.jsonl', encoding='utf-8'):
    if '窓にかいた星' not in l: continue
    try: d = json.loads(l)
    except ValueError: continue
    if d.get('type') != 'assistant': continue
    for c in d['message'].get('content') or []:
        t = c.get('text') if c.get('type') == 'text' else (c.get('input') or {}).get('content', '') if c.get('type') == 'tool_use' else ''
        if isinstance(t, str) and '窓にかいた星' in t and ('⑧' in t or '8 ' in t or '場面' in t):
            i = max(0, t.find('窓にかいた星') - 200)
            k = t[i:i + 2600]
            if k[:300] not in seen:
                seen.add(k[:300]); print('=====', d.get('timestamp'), c.get('type')); print(k)
