# 載っている記事の新しい順と、堂本光一・Endless SHOCK のカード（読むだけ）
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
A = json.load(io.open('tools/pickup_articles.json', encoding='utf-8'))
L = [a for v in (A.values() if isinstance(A, dict) else A) if isinstance(v, list) for a in v]
for a in sorted([a for a in L if not a.get('down')], key=lambda a: a['added'], reverse=True)[:9]: print(a['added'], a['name'], '|', a['href'], '|', a.get('lines'), '|', a.get('watch'))
for e in E:
    s = json.dumps(e, ensure_ascii=False)
    if '堂本光一' in s or 'Endless SHOCK' in s or '堂本' in e['artist']:
        print(e['id'], e['genre'], '|', e['artist'][:50], '|', e['name'][:70], '|', e.get('dateLabel'), '|', [t['type'][:100] for t in e['tickets']][:6])
