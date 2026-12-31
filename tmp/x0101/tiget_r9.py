# -*- coding: utf-8 -*-
# 読むだけ：2027年の公演の枠に「R9年」が付いているか（売り場ごと・12/31 23:44 の時点といま）
import collections, io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
old = C.load(subprocess.run(['git', 'show', 'e84c5eeb5ead:index.html'], capture_output=True).stdout.decode('utf-8'))
now = C.load(io.open('index.html', encoding='utf-8', newline='').read())
PAR = re.compile(r'（([^（）]*?)(\d{1,2}/\d{1,2})([^（）]*公演)）')
for nm, E in (('12/31 23:44', old), ('いま', now)):
    c = collections.defaultdict(collections.Counter)
    for e in E:
        for t in e['tickets']:
            if (t.get('date') or '') < '2027': continue
            m = PAR.search(t['type'])
            if not m: continue
            u = t.get('url') or (e.get('links') or {}).get('official') or str(e.get('links'))
            v = next((k for k in ('tiget', 'ticketdive', 'fany', 'eplus', 'pia', 'livepocket', 'ticketpay', 'tickebo', 'rakuten') if k in u), 'ほか')
            c[v]['R9あり' if 'R' in m.group(0) else 'R9なし'] += 1
    print(nm, {k: dict(x) for k, x in c.items()})
print([ (e['id'], e['artist'] if 'artist' in e else '', e.get('dateLabel'), [t['type'] for t in e['tickets']][:3]) for e in now if e['id'] in (74860, 74861, 74750, 74924)])
