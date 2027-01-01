# 英字の入った名前を人気の順に・よく出る英単語を多い順に
import sys, json, re, unicodedata
from collections import Counter
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
m = json.load(open('js/ev_artists.json', encoding='utf-8')); pop = json.load(open(B.POP, encoding='utf-8')); best, cnt = {}, {}
for e, ns in m['e'].items():
    for n in ns:
        nm = m['n'][str(n)]; cnt[nm] = cnt.get(nm, 0) + 1
        if len(ns) <= 3: best[nm] = max(best.get(nm, 0), pop.get(e, 0))
L = [x for x in m['n'].values() if re.match(r'[^ぁ-んァ-ヶ一-鿿]*[A-Za-z]', unicodedata.normalize('NFKC', x)) and not x.startswith('『')]
L.sort(key=lambda x: (-best.get(x, 0), -cnt.get(x, 0), x))
w = Counter(t for x in L for t in re.findall(r'[a-z]+', unicodedata.normalize('NFKC', x).lower()) if len(t) > 1)
print('英字で始まる名前', len(L), '／単語の種類', len(w)); print([x for x in m['n'].values() if 'LK' in x or 'ilk' in x.lower()])
print('記号入り', [x for x in L if re.search(r'[A-Za-z][!$@*¥0-9∀Λ][A-Za-z]', x)][:60])
if sys.argv[1] == 'n': print(' / '.join(L[:650]))
else: print(' '.join(f'{k}{v}' for k, v in w.most_common(650)))
