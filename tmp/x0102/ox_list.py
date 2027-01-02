# 出演者の欄が公演名のまま（cast_ok が偽）で買える枠があり、まだ名前ページが無い名前を、係に渡す2つの表にする
import sys, os, io, json
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import build_artist_pages as B
A = B.A
today = date(2027, 1, 2)
reg = json.load(open('tools/artist_pages.json', encoding='utf-8'))
files = set(os.listdir('artist'))
events = [e for e in A.extract_events_array('index.html') if e.get('verified') is True and e.get('genre') != 'new']
seen = {}
for ev in events:
    if not B.ticket_rows(ev, today) or B.cast_ok(ev):
        continue
    for n in B.artist_names(ev):
        if B.title_like_name(n, ev) or B.official_x(n):
            continue
        k = B.norm(n)
        if k in reg and ('%s.html' % reg[k]) in files:
            continue
        seen.setdefault(k, {'name': n, 'ids': [], 'ev': ev.get('name'), 'genre': ev.get('genre')})['ids'].append(ev.get('id'))
rows = sorted(seen.values(), key=lambda r: -len(r['ids']))
os.makedirs('tmp/x0102/ox', exist_ok=True)
half = (len(rows) + 1) // 2
for tag, part in (('A', rows[:half]), ('B', rows[half:])):
    with io.open('tmp/x0102/ox/names_%s.txt' % tag, 'w', encoding='utf-8') as f:
        for r in part:
            f.write('%s\t%s\t%s\tid%s\n' % (r['name'], r['genre'], r['ev'], r['ids'][0]))
print('名前 %d（A %d・B %d）' % (len(rows), half, len(rows) - half))
print(' / '.join(r['name'] for r in rows[:260]))
