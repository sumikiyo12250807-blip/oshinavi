# 1/1 の2本の「流れる一覧に出る行」を、いまの登録と突き合わせて材料にする（売り場は読まない）→ sns_facts0101.txt
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
R = 'C:/Users/user/oshinavi/'
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
o = io.open(R + 'tmp/x1228/vid/sns_facts0101.txt', 'w', encoding='utf-8')
for k in 'op':
    rows = json.load(io.open(R + 'tmp/video/matome0101%s/rows_pick.json' % k, encoding='utf-8'))['rows']
    o.write('##### %s %d行\n' % (k, len(rows)))
    for r in rows:
        o.write('%s\n' % json.dumps({a: b for a, b in r.items()}, ensure_ascii=False)[:500])
        for i in r['ids']:
            e = E.get(i)
            if not e: o.write('   %s カードなし\n' % i); continue
            o.write('   %s %s｜%s｜%s｜%s\n' % (i, e['genre'], e.get('name'), (e.get('artist') or '')[:160], e.get('dateLabel')))
            for t in e['tickets']:
                if t.get('startDate') == '2027-01-01': o.write('      %s%s\n' % (t['type'], ' 売切' if t.get('soldout') else ''))
o.close(); print(io.open(R + 'tmp/x1228/vid/sns_facts0101.txt', encoding='utf-8').read())
