# -*- coding: utf-8 -*-
# 朝の便の道具を tmp/x1229 → tmp/x1230 へ写す（日付を1日進める）。写すだけ・起こさない。変えた行は mk_morning30.txt に残す
import ast, io, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
S, T = 'tmp/x1229/', 'tmp/x1230/'
F = ['morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py', 'del_run.py',
     'apply29.py', 'heal_apply29.py', 'ep_started29.py', 'pool_fix29.py', 'push_am29.py', 'after_push29.py', 'assign29.py', 'am_seq29.py', 'morning_go29.py']
R = re.compile(r'(?<!🆕)(12/|12-|12, |(?<!\d)12|(?<![A-Za-z0-9])[A-Za-z_]+)(2[89])(?!\d)')
os.makedirs(T + 'agent_del', exist_ok=True)
rep = io.open(T + 'mk_morning30.txt', 'w', encoding='utf-8')
for f in F:
    if not os.path.exists(S + f):
        print(f, 'もとが無い'); continue
    s = io.open(S + f, encoding='utf-8').read()
    s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_@@', s)
    n = R.sub(lambda m: m[1] + str(int(m[2]) + 1), s)
    n = n.replace('session_@@', 'session_01FQDm4A3QKjwD29cH32GgWb')
    g = re.sub(r'29\.py$', '30.py', f)
    if os.path.exists(T + g):
        print(g, 'もうある＝写さない'); continue
    ast.parse(n)
    io.open(T + g, 'w', encoding='utf-8').write(n)
    print(f, '→', g, '28の残り', sorted(set(re.findall(r'\S*28\b\S*', n)))[:8])
    a, b = s.splitlines(), n.splitlines()
    assert len(a) == len(b)
    rep.write('## %s\n' % g + ''.join('- %s\n+ %s\n' % (x, y) for x, y in zip(a, b) if x != y))
rep.close()
