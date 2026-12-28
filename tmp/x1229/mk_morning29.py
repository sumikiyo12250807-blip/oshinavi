# -*- coding: utf-8 -*-
# 朝の便の道具を tmp/x1228 → tmp/x1229 へ写す（日付を1日進める）。写すだけ・起こさない。変えた行は mk_morning29.txt に残す
#  28→29 と 27→28 を1回で同時に置き換える（順ぐりの置き換えで二重に進まないように）。🆕の付いた覚え書きの日付は動かさない
import ast, io, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
S, T = 'tmp/x1228/', 'tmp/x1229/'
F = ['morning_chain.py', 'morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py', 'del_run.py',
     'apply28.py', 'heal_apply28.py', 'ep_started28.py', 'pool_fix28.py', 'push_am28.py', 'after_push28.py', 'assign28.py', 'am_seq28.py', 'morning_go28.py']
R = re.compile(r'(?<!🆕)(12/|12-|12, |(?<!\d)12|(?<![A-Za-z0-9])[A-Za-z_]+)(2[78])(?!\d)')
os.makedirs(T + 'agent_del', exist_ok=True)
rep = io.open(T + 'mk_morning29.txt', 'w', encoding='utf-8')
for f in F:
    if not os.path.exists(S + f):
        print(f, 'もとが無い'); continue
    s = io.open(S + f, encoding='utf-8').read()
    s = re.sub(r'claude\.ai/code/session_\w+', 'claude.ai/code/session_@@', s)
    n = R.sub(lambda m: m[1] + str(int(m[2]) + 1), s)
    n = n.replace('session_@@', 'session_01FQDm4A3QKjwD29cH32GgWb')
    g = re.sub(r'28\.py$', '29.py', f)
    if os.path.exists(T + g):
        print(g, 'もうある＝写さない'); continue
    ast.parse(n)
    io.open(T + g, 'w', encoding='utf-8').write(n)
    left = sorted(set(re.findall(r'\S*27\b\S*', n)))[:8]
    print(f, '→', g, '27の残り', left)
    a, b = s.splitlines(), n.splitlines()
    assert len(a) == len(b)
    rep.write('## %s\n' % g + ''.join('- %s\n+ %s\n' % (x, y) for x, y in zip(a, b) if x != y))
rep.close()
