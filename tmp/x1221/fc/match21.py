# -*- coding: utf-8 -*-
# 12/21 見回り：見つけた係（F.json）と読み直しの係（verify_F.json）を突き合わせるだけ（入れない）＝fc_apply21.py の前半と同じ比べ方
import io, json, sys
D = 'C:/Users/user/oshinavi/tmp/x1221/fc/'
A = [t for t in json.load(io.open(D + 'F.json', encoding='utf-8')) if t['windows']]
VL = json.load(io.open(D + 'verify_F.json', encoding='utf-8'))
base = lambda u: u.split('#')[0].rstrip('/')
cut = lambda p: p if p == '北海道' else (p or '').rstrip('都府県') if p not in ('記載なし',) else p
nv = lambda v: v.replace(' ', '').replace('　', '').replace('（', '(').replace('）', ')')
key_sh = lambda L: sorted((s['date'], nv(s['venue']), cut(s['pref'])) for s in L)
key_w = lambda L: sorted((x['start'], x['end']) for x in L)
for _v in VL:
    for _s in _v.get('shows') or []:
        if _s.get('pref') in ('記載なし', '', None):
            _m = [s for t in A for s in t['shows'] if s['date'] == _s['date'] and s['venue'].replace(' ', '') == _s['venue'].replace(' ', '')]
            if _m:
                _s['pref'] = _m[0]['pref']
out = io.open(D + 'match21.txt', 'w', encoding='utf-8')
ok = []
for t in A:
    cand = [v for v in VL if base(v['url']) == base(t['url'])]
    a1, a2 = key_sh(t['shows']), key_w(t['windows'])
    same = [v for v in cand if key_sh(v.get('shows') or []) == a1]
    hit = same if same and set(a2) <= set(x for v in same for x in key_w(v.get('windows') or [])) else []
    if hit:
        ok.append(t); out.write('✓ 一致 %s｜%s｜公演 %d｜受付 %s\n' % (t['artist'], t['name'], len(a1), a2))
    else:
        out.write('✗ %s｜%s\n   見つけた側 公演 %s\n   見つけた側 受付 %s\n' % (t['artist'], t['name'], a1, a2))
        for v in cand:
            out.write('   読み直し %s｜公演 %s｜受付 %s\n' % (v.get('fc'), key_sh(v.get('shows') or []), key_w(v.get('windows') or [])))
json.dump(ok, io.open(D + 'ok_F.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
out.write('一致 %d / %d\n' % (len(ok), len(A)))
out.close()
print(len(ok), len(A))
