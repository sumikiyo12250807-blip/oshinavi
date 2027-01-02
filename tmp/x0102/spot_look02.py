# 組2 の直しの前に同じ形を並べる（見るだけ）
import io, json, re, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); T = '2027-01-02'
f = lambda e: (e['id'], e['name'][:44], e['artist'][:34], e['venue'][:26], e['prefecture'], e['genre'], e.get('_extraGenres'), e.get('_piaSub'), (e['tickets'] or [{}])[0].get('url', '')[:60])
print('■ 落語っぽいのに演劇')
[print(f(e)) for e in E if e['genre'] == 'engeki' and 'owarai' not in (e.get('_extraGenres') or []) and re.search(r'落語|三遊亭|柳家|独演会|寄席|林家|春風亭|古今亭|立川|桂|笑福亭', e['name'] + e['artist'])]
print('■ 県が空（これから・新着いがい）')
b = [e for e in E if not e['prefecture'] and e['date'] >= T and e['genre'] != 'new']; print(len(b))
[print(e['id'], '|', e['venue'][:50], '|', e['name'][:30]) for e in b]
print('■ 74576'); print(json.dumps(next(e for e in E if e['id'] == 74576), ensure_ascii=False, indent=1))
