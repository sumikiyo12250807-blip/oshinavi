# -*- coding: utf-8 -*-
# 12/21 見回り：入れる前の下ごしらえ
#  ① G.json＝一致した7件からカードのある2件（シド・スーパー登山部＝add_win21 で枠を足した）を外した5件・verify_G.json は読み直しの写し
#  ② fc_apply21.py の比べ方を match21 と同じに（全角の空白・かっこを揃える／同じ公演の受付は読み直しの件をまとめて比べる）・日付と署名を今日に
import io, json, re
D = 'C:/Users/user/oshinavi/tmp/x1221/fc/'
ok = json.load(io.open(D + 'ok_F.json', encoding='utf-8'))
G = [t for t in ok if t['artist'] not in ('シド', 'スーパー登山部')]
json.dump(G, io.open(D + 'G.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(json.load(io.open(D + 'verify_F.json', encoding='utf-8')), io.open(D + 'verify_G.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
s = io.open(D + 'fc_apply21.py', encoding='utf-8').read()
a = "def key_sh(L):\n    return sorted((s['date'], s['venue'].replace(' ', ''), s['pref']) for s in L)"
b = "nv = lambda v: v.replace(' ', '').replace('\\u3000', '').replace('（', '(').replace('）', ')')\ncut = lambda p: p if p in ('北海道', '記載なし') else (p or '').rstrip('都府県')\ndef key_sh(L):\n    return sorted((s['date'], nv(s['venue']), cut(s['pref'])) for s in L)"
assert s.count(a) == 1
s = s.replace(a, b)
a2 = "    v = next((v for v in cand if key_sh(v.get('shows') or []) == key_sh(t['shows'])), cand[0] if cand else None)\n    if not v:\n        w('✗ 読み直しなし %s' % t['name']); continue\n    a1, b1 = key_sh(t['shows']), key_sh(v.get('shows') or [])\n    a2, b2 = key_w(t['windows']), key_w(v.get('windows') or [])"
b2 = "    same = [v for v in cand if key_sh(v.get('shows') or []) == key_sh(t['shows'])]\n    v = same[0] if same else (cand[0] if cand else None)\n    if not v:\n        w('✗ 読み直しなし %s' % t['name']); continue\n    a1, b1 = key_sh(t['shows']), key_sh(v.get('shows') or [])\n    a2, b2 = key_w(t['windows']), sorted(x for u in (same or [v]) for x in key_w(u.get('windows') or []))"
assert s.count(a2) == 1
s = s.replace(a2, b2)
print([l for l in s.splitlines() if re.search(r'session_|12/1[0-9]|2026-12-1', l)][:10])
io.open(D + 'fc_apply21.py', 'w', encoding='utf-8', newline='').write(s)
print(len(G), [t['artist'] for t in G])
