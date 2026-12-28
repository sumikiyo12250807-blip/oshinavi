# -*- coding: utf-8 -*-
# merge_same29 の結果を控え（bak）と比べる：消えたカードごとに、枠の文字・日付・印と公演の番号が残りのカードにあるか／ほかのカードが1字も変わっていないか
import io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
def L(p): return {e['id']: e for e in C.load(io.open(p, encoding='utf-8', newline='').read())}
O, N = L('tmp/x1229/index.html.bak_1229_merge'), L('index.html')
gone = set(O) - set(N); plus = set(N) - set(O)
log = io.open('logs/removed_2026-12-29.md', encoding='utf-8').read()
to = {int(a): int(b) for a, b in re.findall(r'- id(\d+) .*? → id(\d+) に寄せた', log)}
sig = lambda t: (t.get('type'), t.get('date'), bool(t.get('soldout')), bool(t.get('saleEnded')), bool(t.get('presaleEnded')))
bad = 0
for g in sorted(gone):
    a = N.get(to.get(g))
    if not a: print('行き先がない', g); bad += 1; continue
    miss = {sig(t) for t in O[g]['tickets']} - {sig(t) for t in a['tickets']}
    lost = {sig(t) for t in O[a['id']]['tickets']} - {sig(t) for t in a['tickets']}
    cds = set(re.findall(r'eventCd=(\w+)', json.dumps(O[g]))) - set(re.findall(r'eventCd=(\w+)', json.dumps(a)))
    links = [k for k, v in O[g]['links'].items() if v and not a['links'].get(k)]
    if miss or lost or cds or links or O[g].get('genre') != a.get('genre'): print('見る', g, '→', a['id'], miss, lost, cds, links, O[g].get('genre'), a.get('genre'), a['name'][:30]); bad += 1
changed = {i for i in N if i in O and O[i] != N[i]}
print('消えた', len(gone), '増えた', len(plus), '寄せ先以外で変わった', len(changed - set(to.values())), '食い違い', bad)
