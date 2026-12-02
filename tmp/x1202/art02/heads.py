# -*- coding: utf-8 -*-
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
D = 'C:/Users/user/oshinavi/tmp/x1202/art02/'
o = []
for s in ('tendouyoshimi', 'nakamurakaho', 'yamasato140'):
    o.append('##### ' + s)
    o += io.open(D + s + '.md', encoding='utf-8').read().splitlines()[:5]
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
K = {'tendouyoshimi': lambda e: '天童よしみ' in (e.get('name') or '') + (e.get('artist') or ''),
     'nakamurakaho': lambda e: '中村佳穂' in (e.get('name') or '') + (e.get('artist') or ''),
     'yamasato140': lambda e: '山里亮太の140' in (e.get('name') or '')}
for k, f in K.items():
    hit = [e for e in E if f(e)]
    o.append('### %s %d' % (k, len(hit)))
    for e in hit:
        live = [t for t in e.get('tickets') or [] if (t.get('date') or '') >= '2026-12-02']
        o.append('id%s %s｜%s｜%s｜%s｜生きた枠 %d' % (e['id'], (e.get('name') or '')[:50], e.get('date'), (e.get('venue') or '')[:25], e.get('genre'), len(live)))
io.open(D + 'heads.txt', 'w', encoding='utf-8').write('\n'.join(o))
