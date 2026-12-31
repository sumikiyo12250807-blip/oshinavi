# -*- coding: utf-8 -*-
# 札のない新着：同じ出演者のカードが OSHINAVI にもうあって札が1つにそろう分／名前で調べる分（読むだけ）
import io, re, sys, json, collections, unicodedata
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(s)
V = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', s, re.S).group(1))) - {'new'}
n = lambda x: re.sub(r'\s+', '', unicodedata.normalize('NFKC', x or '')).lower()
sp = lambda x: [n(p) for p in re.split(r'[／/、,]| / ', x or '') if len(n(p)) >= 2]
G = collections.defaultdict(collections.Counter)
for e in E:
    if e['genre'] in V and e['genre'] != 'other':
        L = sp(e.get('artist'))
        if len(L) == 1: G[L[0]][e['genre']] += 1
N = [e for e in E if e['genre'] == 'new' and e.get('_genre') not in V]
hit, rest = [], []
for e in N:
    L = sp(e.get('artist')); g = [G[p].most_common(1)[0][0] for p in L if p in G and len(G[p]) == 1]
    (hit if len(L) == 1 and g else rest).append(e)
    if len(L) == 1 and g: e['_g'] = g[0]
print('札なし', len(N), '同じ出演者のカードで分かる', len(hit), '調べる', len(rest))
for e in hit[:12]: print(e['id'], e['_g'], '|', e['artist'][:40], '|', e['name'][:40])
print('出演者の数', collections.Counter(min(len(sp(e.get('artist'))), 5) for e in rest))
print('公演日', sorted(e['date'] for e in rest)[:3], collections.Counter(e['date'][:7] for e in rest).most_common(6))
for e in rest[::40]: print(e['id'], '|', (e.get('artist') or '')[:60], '|', e['name'][:50], '|', e.get('_srcgenre'), e.get('_genreBySearch'))
json.dump([{'id': e['id'], 'artist': e.get('artist'), 'name': e['name'], 'venue': e.get('venue')} for e in rest], io.open('tmp/x1231/td_rest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({str(e['id']): e['_g'] for e in hit}, io.open('tmp/x1231/td_hit.json', 'w', encoding='utf-8'))
