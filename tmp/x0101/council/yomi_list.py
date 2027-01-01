# 漢字の入った名前と機械の読みを、フォロワーの多い順に出す
import sys, json, io, re
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
m = json.load(open('js/ev_artists.json', encoding='utf-8')); pop = {k: v for k, v in json.load(open(B.POP, encoding='utf-8')).items()}
best, cnt = {}, {}
for e, ns in m['e'].items():
    for n in ns:
        nm = m['n'][str(n)]; cnt[nm] = cnt.get(nm, 0) + 1
        if len(ns) <= 3: best[nm] = max(best.get(nm, 0), pop.get(e, 0))
K = [x for x in m['n'].values() if re.search(r'[一-鿿々]', x) and not x.startswith('『')]
K.sort(key=lambda x: (-best.get(x, 0), -cnt.get(x, 0), x))
print('漢字の名前', len(K), '／手直しの表', len(json.load(open(B.YOMI_FIX, encoding='utf-8'))) if B.os.path.exists(B.YOMI_FIX) else 0)
print([(x, B.kana_key(x)) for x in K if '見取' in x])
a, b = int(sys.argv[1]), int(sys.argv[2])
print(' '.join(f'{x}={B.kana_key(x)}' for x in K[a:b]))
