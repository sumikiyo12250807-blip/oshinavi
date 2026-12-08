# -*- coding: utf-8 -*-
# 公演はこれからなのに、締切（date）が昨日以前の枠がいくつ残っているか数える（読むだけ）
import io, re, json, collections
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'index.html', encoding='utf-8').read()
TODAY = '2026-12-09'
o = io.open(R + 'tmp/x1209/count_past_slots.txt', 'w', encoding='utf-8')
n_e = n_t = 0
by_vendor = collections.Counter()
by_date = collections.Counter()
ex = []
for line in s.split('\n'):
    if not line.startswith('{"id":'):
        continue
    try:
        e = json.loads(line.rstrip().rstrip(','))
    except Exception:
        continue
    if (e.get('date') or '') < TODAY:
        continue
    past = [t for t in e.get('tickets', []) if t.get('date') and t['date'] < TODAY]
    if not past:
        continue
    n_e += 1; n_t += len(past)
    for t in past:
        u = t.get('url') or ''
        v = re.sub(r'^https?://([^/]+).*', r'\1', u)
        by_vendor[v] += 1
        by_date[t['date']] += 1
    if len(ex) < 15:
        ex.append('%s %s ｜ %s' % (e['id'], e.get('name', '')[:40], ' ／ '.join('%s[%s]' % (t['type'][:50], t['date']) for t in past)))
o.write('公演これから・締切が過ぎた枠のあるカード %d 件・枠 %d\n' % (n_e, n_t))
o.write('売り場 %s\n' % by_vendor.most_common(12))
o.write('締切の日 %s\n' % sorted(by_date.items())[-12:])
o.write('\n'.join(ex) + '\n')
o.close()
