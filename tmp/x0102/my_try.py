# 直した表の試し（いまのページと台帳から作る。--write で js/ev_artists.json に書く）
import collections, io, json, os, random, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, build_artist_pages as B
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); m = json.load(io.open('js/ev_artists.json', encoding='utf-8'))
rest = json.load(io.open('tools/artist_rest.json', encoding='utf-8'))
pages = {B.norm(r['name']): (int(n), r['name']) for n, r in rest.items() if os.path.exists('artist/%s.html' % n)}
em0 = {int(k): v for k, v in m['e'].items()}; nm0 = {int(k): v for k, v in m['n'].items()}
nm, em = B.oshi_map(E, em0, nm0, pages)
print('前', len(em0), '後', len(em), '全部', len(E), '｜ページのないもの', sum(1 for v in em.values() for x in v if not os.path.exists('artist/%s.html' % x)), '｜名前なし', sum(1 for v in em.values() for x in v if x not in nm))
new = [e for e in E if e['id'] in em and e['id'] not in em0]; random.seed(2)
for e in random.sample(new, 30): print('  ', e['id'], '|', (e.get('artist') or '')[:60], '→', [nm[x] for x in em[e['id']]][:6], len(em[e['id']]))
no = [e for e in E if e['id'] not in em]; print('残り', len(no), collections.Counter(e['genre'] for e in no).most_common(12)); print(max(map(len, em.values())), 73425 in em, 74842 in em)
t = json.dumps({'n': nm, 'e': em}, ensure_ascii=False, separators=(',', ':')); print('大きさ', len(t.encode()))
if '--write' in sys.argv: io.open('js/ev_artists.json', 'w', encoding='utf-8').write(t)
