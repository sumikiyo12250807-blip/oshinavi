# -*- coding: utf-8 -*-
# 今夜だけの段（rest31.py＝昼に見つけた8件・CoRich の発売日の見直し・ぴあ全体）を作り、鎖 night_chain31.py を今夜の順に直す
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1230/rest30.py', encoding='utf-8').read()
s = s.replace('noon30', 'noon31').replace('rest30', 'rest31').replace('tmp/x1230/', 'tmp/x1231/').replace('12/31 夜中', '1/1 夜中')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep("    ids = '523,3834,36105,52355,55976,61411,64953,69488,69940,42561,72969,3676,5181,27040,59966,66622'\n",
    "    ids = '4349,43002,48621,52467,61028,61410,59908,5760'   # 12/31 昼の見直しで見つけた足りない受付・締切ずれ\n")
rep("12/30 のぴあの見直しの取りこぼし %d枚", "12/31 のぴあの見直しで見つけた足りない受付 %d枚")
rep("else:\n    end = n", """elif mode == 'corich':   # 🆕 登録したあとに発売日が変わる（64887 劇団口約束 12/31 → 1/10）＝これから発売の分を今の CoRich と比べる
    sys.path.insert(0, 'tools')
    import compact_events as C, re
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    ids = sorted({e['id'] for e in E for t in e['tickets'] if 'corich.jp' in (t.get('url') or '') and (t.get('startDate') or '') >= '2027-01-01'})
    W('CoRich これから発売 %d枚' % len(ids))
    t = run(['tools/gate_corich_slots.py', '--ids', ','.join(map(str, ids)), '--apply'], 'rest31_corich.txt')
    W(' / '.join(l for l in t.splitlines() if l.startswith('===')))
    run(['tools/compact_events.py', '--apply'], 'rest31_corich_compact.txt')
    g = run(['tools/gate_fields.py'], 'rest31_corich_fields.txt')
    ok = render('corich') and io.open(D + 'rest31_corich_fields.txt', encoding='utf-8').read().startswith('rc=0')
    if ok:
        msg('msg_rest31_corich.txt', '1/1 夜中（commit だけ）：CoRich のこれから発売 %d枚を売り場と見直し（発売日・会期・会場）' % len(ids))
        run(['tmp/x1112/commit.py', D + 'msg_rest31_corich.txt', 'index.html', D + 'rest31.py'], 'rest31_corich_commit.txt')
    else:
        W('🚨 番人＝commit しない（あたしが見る）')
else:
    end = n""")
s = s.replace('今夜は木曜の朝', '今夜は金曜の朝')
io.open('tmp/x1231/rest31.py', 'w', encoding='utf-8').write(s)
p = 'tmp/x1231/night_chain31.py'
s = io.open(p, encoding='utf-8').read()
rep("('rest30.py', ['sweep'], (2, 0))", "('rest31.py', ['sweep'], (2, 0))")
rep("('day/tour_add30.py', [], None), ", "")
rep("('zero_night31.py', [], (1, 45)), ('rest30.py', ['all'], (1, 40)),", "('rest31.py', ['corich'], None), ('zero_night31.py', [], (1, 45)), ('rest31.py', ['all'], (1, 40)),")
s = s.replace('cd_night30.txt', 'cd_night31.txt')
rep("D + 'cd_fill.py', 'probe'", "'tmp/x1230/cd_fill.py', 'probe'")
rep('# 12/31 は木曜の朝', '# 1/1 は金曜の朝')
io.open(p, 'w', encoding='utf-8').write(s)
for f in ('rest31.py', 'night_chain31.py', 'night_1231.py', 'night_collect31.py', 'night_onsale31.py', 'night_extra31.py', 'zero_night31.py', 'night_more31.py', 'ov_night31.py', 'corich31.py', 'night_fany31.py', 'overnight_1231.py', 'pref31n.py'):
    compile(io.open('tmp/x1231/' + f, encoding='utf-8').read(), f, 'exec'); print('ok', f)
print(io.open('tmp/x1231/rest31.py', encoding='utf-8').read()[2100:])
