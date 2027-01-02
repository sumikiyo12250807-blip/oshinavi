# -*- coding: utf-8 -*-
"""e+ の点検で見つかったのに、直らずに残っている枠を数える（2027-01-02 55712 から・読むだけ・報告だけ）。

毎日の点検（reconcile_eplus --third＝3日で一周）の控えの新しい3日分を読み、いまのカードに同じ飛び先の枠が
点検の時と同じ文字のまま残っていれば出す。直す道具が「触らず」にした分は誰も見ないと何週間も残る
（55712＝12/11 に受付が終わっていたのに「〜1/10」のまま3週間）。
出たら：python tools/reconcile_eplus.py --ids … → tools/fix_eplus_fails.py <控え> --apply → 残りは売り場を見て手で直す。

  python tools/gate_eplus_leftover.py        # 残りがあれば exit 4（push は止めない・その日のうちに直す）
"""
import glob, io, json, os, re, sys, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.stdout.reconfigure(encoding='utf-8')
F = sorted((f for f in glob.glob(R + 'tmp/x*/*rec*.txt') if re.search(r'rec_eplus\.txt$|ep_rec2\.txt$', f) and time.time() - os.path.getmtime(f) < 4 * 86400), key=os.path.getmtime)
E = {e['id']: e for e in (json.loads(l.strip().rstrip(',')) for l in io.open(R + 'index.html', encoding='utf-8') if l.startswith('{"id":'))}
T = time.strftime('%Y-%m-%d'); last = {}
for f in F:
    L = io.open(f, encoding='utf-8', errors='replace').read().splitlines()
    m = re.search(r'--ids ([\d,]+)', L[0]) if L else None
    for a, b in zip(L, L[1:]):
        m = re.match(r'\s+id(\d+) t(\d+) \[([^\]]+)\] (.*)', a); u = b.strip()
        if m and u.startswith('http') and re.match(r'c-|b-|s-|FETCH', m[3]): last.setdefault((int(m[1]), u), []).append((os.path.getmtime(f), m[3], m[4]))
ok = json.load(io.open(R + 'tools/eplus_left_ok.json', encoding='utf-8')) if os.path.exists(R + 'tools/eplus_left_ok.json') else {}
new = [f for f in F if f.endswith('ep_rec2.txt')]; cut = os.path.getmtime(new[-1]) if new else 0
out = []
for (i, u), v in last.items():
    e = E.get(i); k = '%d %s' % (i, u)
    if not e or k in ok: continue
    t, code, d = max(v)
    if t < cut and t < cut - 1: continue          # 直したあとの点検し直し（ep_rec2）で消えた分
    for x in e['tickets']:
        if x.get('url') != u or x['date'] < T: continue
        if code.startswith('s-') != bool(x.get('soldout')): continue      # もう直っている
        if code == 'b-発売前化' and x['type'].endswith('発売'): continue      # これから売る枠はこの形で正しい
        w = re.search(r'badge締切 (\S+) !=', d)
        if w and not x['type'].endswith(w[1]): continue
        out.append('%d %s | %s %s | %s | %s' % (i, e['name'][:28], code, d[:44], x['type'][:60], u)); break
print('e+ の点検で見つかって残っている枠', len(out), '／控え', len(F)); [print('  ', x) for x in out]
sys.exit(4 if out else 0)
