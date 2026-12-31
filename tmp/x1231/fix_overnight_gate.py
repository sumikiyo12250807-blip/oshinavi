# 夜通しの e+ の番人1：「注意」の行の id まで外していた → --json の bad・公演の抜け・読めない だけを外す
# 番人2：unread は [id, 名前, わけ] の並びなのに dict の時だけ見ていた → どちらの形でも外す
# 今夜の道具は 20:17 に mk_night_auto.py が tmp/x1230/overnight_1230.py を写して作る＝写し元を直す
import io, json, os
os.chdir('C:/Users/user/oshinavi')
p = 'tmp/x1230/overnight_1230.py'
b = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in b else '\n'; s = b.replace('\r\n', '\n')
def r(a, c):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, c)
r("""        g1 = run(['tools/gate_eplus_slots.py', W + 'built.json'], 'gate1.txt', timeout=4 * 3600)
        bad = {int(x) for x in re.findall(r'id(\\d{5})', g1.stdout)}
""", """        def out_ids(p):   # 番人の結果から外す id（枠数が違う・公演の抜け・読めない）。「注意」だけの行は外さない。結果が無ければ None
            if not os.path.exists(p):
                return None
            g = json.load(io.open(p, encoding='utf-8'))
            return {int(b['id']) for b in g.get('bad') or []} | {int(m['id']) for m in g.get('missing_shows') or []} | {int(u['id'] if isinstance(u, dict) else u[0]) for u in g.get('unread') or []}
        for q in ('gate1.json', 'ok_gate.json'):
            if os.path.exists(W + q):
                os.remove(W + q)   # 前の結果を読まない
        run(['tools/gate_eplus_slots.py', W + 'built.json', '--json', W + 'gate1.json'], 'gate1.txt', timeout=4 * 3600)
        bad = out_ids(W + 'gate1.json')
        if bad is None:
            L('番人1の結果が無い＝入れない')
            bad = {e['id'] for e in B}
""")
r("""        g = json.load(io.open(W + 'ok_gate.json', encoding='utf-8')) if os.path.exists(W + 'ok_gate.json') else None
        if g is not None:
            drop = {int(b['id']) for b in g.get('bad') or []} | {int(m['id']) for m in g.get('missing_shows') or []}
            for u in g.get('unread') or []:
                if isinstance(u, dict) and u.get('id') is not None:
                    drop.add(int(u['id']))
""", """        drop = out_ids(W + 'ok_gate.json')
        if drop is not None:
""")
compile(s, p, 'exec')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); print('ok')
