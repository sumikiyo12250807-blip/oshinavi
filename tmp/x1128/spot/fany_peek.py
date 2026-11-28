# -*- coding: utf-8 -*-
# 41825（FANY event 22529・受付 56928）が一覧の写しにどう載っているか
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_fany_entries as BF
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/fany_peek.txt', 'w', encoding='utf-8')
for f in ('fany_1127n.json', 'fany_1126.json'):
    d = json.load(io.open('C:/Users/user/oshinavi/tmp/' + f, encoding='utf-8'))
    ps = [p for p in d['performances'] if str(p.get('event_id')) == '22529' or str(p.get('id')) == '56928']
    out.write('## %s 公演 %d 件中 %d\n' % (f, len(d['performances']), len(ps)))
    for p in ps:
        out.write('keys %s\n' % sorted(p.keys()))
        for k, v in p.items():
            if any(s in k for s in ('perform', 'cast', 'artist', 'player', 'name')):
                out.write('  %s = %s\n' % (k, str(v)[:300]))
        out.write('  artist_of → %s\n' % BF.artist_of(p))
out.close()
print('ok')
