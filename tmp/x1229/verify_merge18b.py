# -*- coding: utf-8 -*-
# merge18 の点検：枠の文字から、カード名の【】〈〉と同じ【…】だけを外して控えと比べる。日付・印・公演の番号・リンク・ジャンルはそのまま比べる
#  名前から外した期間は、消えた側と残った側のカード名どうしでも同じか見る
import io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
def L(p): return {e['id']: e for e in C.load(io.open(p, encoding='utf-8', newline='').read())}
O, N = L('tmp/x1229/index.html.bak_1229_merge18'), L('index.html')
gone = set(O) - set(N); plus = set(N) - set(O)
log = io.open('logs/removed_2026-12-29.md', encoding='utf-8').read()
to = {int(a): int(b) for a, b in re.findall(r'- id(\d+) .*? → id(\d+) に寄せた', log)}
n = lambda z: re.sub(r'[\s　]', '', re.sub(r'[～〜~]', '~', z.replace('／', '/')))
marks = lambda e: {n(x) for x in re.findall(r'[【〈<]([^】〉>]*)[】〉>]', e['name'])}
def sig(t, e):
    ty = t.get('type') or ''
    for w in re.findall(r'【([^】]*)】', ty):
        if n(w) in marks(e): ty = ty.replace('【%s】' % w, '')
    return (n(ty), t.get('date'), t.get('startDate')) + tuple(bool(t.get(k)) for k in ('soldout', 'saleEnded', 'presaleEnded', 'saleUntilSoldOut', 'saleEndUnknown'))
bad = 0
for g in sorted(gone):
    a = N.get(to.get(g))
    if not a: print('行き先がない', g); bad += 1; continue
    b = O[g]
    S = {sig(t, a) for t in a['tickets']}
    miss = {sig(t, b) for t in b['tickets']} - S
    lost = {sig(t, O[a['id']]) for t in O[a['id']]['tickets']} - S
    cds = set(re.findall(r'eventCd=(\w+)', json.dumps(b))) - set(re.findall(r'eventCd=(\w+)', json.dumps(a)))
    links = [k for k, v in b['links'].items() if v and not a['links'].get(k)]
    fld = [k for k in ('date', 'prefecture', 'venue', 'genre') if b.get(k) != a.get(k)]
    if miss or lost or cds or links or fld or marks(b) != marks(a):
        bad += 1; print('見る', g, '→', a['id'], '枠', miss, lost, S, cds, links, [(k, b.get(k), a.get(k)) for k in fld], marks(b), marks(a))
changed = {i for i in N if i in O and O[i] != N[i]}
print('消えた', len(gone), '増えた', len(plus), '寄せ先以外で変わった', len(changed - set(to.values())), '食い違い', bad)
