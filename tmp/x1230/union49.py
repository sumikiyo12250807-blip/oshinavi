# -*- coding: utf-8 -*-
# 12/30 朝：ぴあ全体の取り直しで止まった49枚に、正しい控え（heal_stale.json）で足し算を当てる
#  あわせて ①売り切れ→発売中に戻った7枚は古い売り切れの枠を外す ②会期が延びた2枚の日付 → 番人 → commit（push しない・売り場は読まない）
import io, os, re, subprocess, sys, time, shutil
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C, heal_stale_deadlines as H
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'; D = 'tmp/x1230/'
BACK = (49288, 55855, 60340, 61790, 62073, 64146, 66498)
strip = lambda s: re.sub(r'【[^】]*】', '', H.base_type(s))
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return r.returncode, r.stdout + r.stderr
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'union49'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
ok = False
try:
    shutil.copy('index.html', 'index.html.bak_1230_union49')
    n0 = len(C.load(io.open('index.html', encoding='utf-8', newline='').read()))
    rc, o = run([sys.executable, 'tools/heal_union_stale.py', '--full-src', '--apply'])
    print('足し算', rc, o.strip().splitlines()[-2:], '消える枠の印', o.count('🚨'))
    assert rc == 0 and '🚨' not in o
    t = io.open('index.html', encoding='utf-8', newline='').read()
    a, z, E = C.locate(t); B = {e['id']: e for e in E}
    for i in BACK:
        T = B[i]['tickets']
        live = [x for x in T if not x.get('soldout')]
        out = [x for x in T if x.get('soldout') and any(strip(x['type']) == strip(l['type']) for l in live)]
        assert len(live) == 1 and len(out) == 1, (i, T)
        if out[0].get('startDate') and not live[0].get('startDate'):
            live[0]['startDate'] = out[0]['startDate']
        if out[0].get('url') and not live[0].get('url'):
            live[0]['url'] = out[0]['url']
        B[i]['tickets'] = [x for x in T if x is not out[0]]
        print(' 戻った', i, B[i]['name'][:24], [(x['type'], '売切' if x.get('soldout') else '発売中') for x in B[i]['tickets']])
    B[1401].update(date='2027-09-05', dateLabel='2026年11月15日(日)〜2027年9月5日(日) 全国ツアー')
    B[35609].update(date='2027-01-18', dateLabel='2026年11月9日(月)〜2027年1月18日(月) 愛知 ミッドランドスクエア シネマ2 スクリーン8')
    new = t[:a] + C.dump(E, True, '\r\n') + t[z:]
    assert C.load(new) == E and len(E) == n0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    P = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env) for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py'], [sys.executable, 'tools/gate_dup_cards.py'], [sys.executable, 'tmp/heal_head_compare_1805.py'])]
    R = [p.communicate()[0].decode('utf-8', 'replace') for p in P]
    print('画面', P[0].returncode, R[0].strip()[-330:])
    print('\n'.join(l for l in R[1].splitlines() if l.startswith('=== 集計')))
    print(R[2].strip()[-200:]); print('HEAD比べ', R[3].strip()[-900:])
    ok = P[0].returncode == 0
finally:
    os.remove(LK)
# 道具の穴：全体の取り直しのあとの足し算が、--ids 用の控え（heal_ids.json）を読んで49枚とも空振りしていた
p = 'tmp/x1229/noon29.py'
s = io.open(p, encoding='utf-8').read()
old = "run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'noon29_%s_union.txt' % tag)"
assert s.count(old) == 1
s = s.replace(old, "run(['tools/heal_union_stale.py', '--full-src' if tag == 'all' else '--ids-src', '--apply'], 'noon29_%s_union.txt' % tag)   # 🆕12/30 全体の取り直し（all）の控えは heal_stale.json")
io.open(p, 'w', encoding='utf-8').write(s)
if not ok:
    print('🚨 画面の番人＝commit しない'); sys.exit(1)
io.open(D + 'msg_union49.txt', 'w', encoding='utf-8').write(
    '12/30 朝（commit だけ・昼の push で公開）：ぴあ全体の取り直しで止まった49枚に足し算（控えの取り違えで空振りしていた）／売り切れから発売中に戻った7枚／いきものがかり・ENPLEX の会期／道具の穴を直した\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
print('commit', run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_union49.txt', 'index.html', D + 'union49.py', p])[0])
