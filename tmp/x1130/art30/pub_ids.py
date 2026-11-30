# -*- coding: utf-8 -*-
# 記事6本（11/29・11/30 すちこ「記事OK」）の対象カードを今の index.html から拾う（見るだけ）
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
K = {
    'ngk_feb': lambda e: (e.get('name') or '').startswith('本公演') and (e.get('date') or '').startswith('2027-02') and 'グランド花月' in (e.get('venue') or ''),
    'musiclane': lambda e: 'Music Lane' in (e.get('name') or ''),
    'shimane': lambda e: '島根スサノオマジック' in (e.get('name') or '') + (e.get('artist') or ''),
    'takechiyo': lambda e: '竹千代' in (e.get('name') or ''),
    'hanzakiyoshiko': lambda e: re.search(r'半[崎﨑]美子', (e.get('name') or '') + (e.get('artist') or '')),
    'shimazuaya': lambda e: '島津亜矢' in (e.get('name') or '') + (e.get('artist') or ''),
}
out = io.open('C:/Users/user/oshinavi/tmp/x1130/art30/pub_ids.txt', 'w', encoding='utf-8')
for k, f in K.items():
    hit = [e for e in E if f(e)]
    out.write('##### %s %d\n' % (k, len(hit)))
    for e in hit:
        live = [t for t in e.get('tickets') or [] if (t.get('date') or '') >= '2026-11-30']
        out.write('id%s %s｜%s｜%s｜%s｜生きた枠 %d｜%s\n' % (e['id'], (e.get('name') or '')[:50], e.get('date'), (e.get('venue') or '')[:25], e.get('genre'), len(live),
                  ' / '.join((t.get('type') or '')[:40] for t in live[:3])))
    out.write('IDS ' + ','.join(str(e['id']) for e in hit) + '\n')
out.close()
print('ok')
