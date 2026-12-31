# 読み直しの結果は受付ごとに分かれている＝同じページ・同じ公演の分を1件にまとめる（元は verify_N_raw.json に残す）／枠の名前を短く／もうあるカードを一覧
import io, json, os, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools'); import compact_events as C
os.chdir('C:/Users/user/oshinavi/tmp/x1231/fc')
raw = 'verify_N_raw.json'
if not os.path.exists(raw): os.replace('verify_N.json', raw)
V = json.load(io.open(raw, encoding='utf-8')); M = {}
for v in V:
    k = (v['url'], tuple(sorted((s['date'], s['venue']) for s in v['shows'])))
    if k in M: M[k]['windows'] += v['windows']; M[k]['fc'] += '／' + v['fc']
    else: M[k] = json.loads(json.dumps(v))
json.dump(list(M.values()), io.open('verify_N.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
F = json.load(io.open('N.json', encoding='utf-8'))
for t in F:
    if t['artist'].startswith("D'ESP"):
        t['windows'][0]['fc'] = '各ファンクラブ先行・4/3は［un］Beautiful会員だけ'; t['windows'][1]['fc'] = '各ファンクラブ二次先行・4/3は［un］Beautiful会員だけ'
json.dump(F, io.open('N.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
E = C.load(io.open('../../../index.html', encoding='utf-8', newline='').read())
nm = lambda s: re.sub(r"[\s　・’'‘]", '', s or '').lower()
for t in F:
    d = {s['date'] for s in t['shows']}
    print('●', t['artist'], t['name'][:40])
    for e in E:
        if nm(t['artist']) in nm(e.get('artist')) or nm(t['artist']) in nm(e.get('name')):
            print('   ', e['id'], e['genre'], e['name'][:46], e['date'], '★同じ終わりの日' if e['date'] in d else '', len(e['tickets']), (e['tickets'] or [{}])[0].get('type', '')[:60])
print(re.findall(r'===[^\n]*704712[^\n]*\n(?:  [^\n]*\n)+', io.open('n_hits.txt', encoding='utf-8').read()))
