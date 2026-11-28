# -*- coding: utf-8 -*-
# 直した reconcile_pia を抜き打ちの30件（ぴあのある分）と県の多いツアーで流し、直す前（HEAD の道具）と STALE を比べる
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = []
for g in (1, 2):
    for e in json.load(io.open('tmp/x1128/spot/sample_%d.json' % g, encoding='utf-8')):
        s = json.dumps(e, ensure_ascii=False)
        if 'pia.jp' in s and e['id'] not in (54215,):
            ids.append(e['id'])
ids += [4362, 4332, 3542, 53835]
ids = sorted(set(ids))
old = subprocess.run(['git', 'show', 'HEAD:tools/reconcile_pia.py'], capture_output=True, encoding='utf-8').stdout
io.open('tmp/x1128/spot/_old_reconcile_pia.py', 'w', encoding='utf-8').write(old)
out = io.open('tmp/x1128/spot/recon_test.txt', 'w', encoding='utf-8')
out.write('ids %d: %s\n' % (len(ids), ','.join(map(str, ids))))
for tag, path in (('新', 'tools/reconcile_pia.py'), ('旧', 'tmp/x1128/spot/_old_reconcile_pia.py')):
    r = subprocess.run([sys.executable, path, '--ids', ','.join(map(str, ids))], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env,
                       cwd='C:/Users/user/oshinavi')
    lines = [l for l in r.stdout.splitlines() if 'STALE' in l or 'MISSING' in l or '集計' in l or l.startswith(('❌', '🚨', '💤', '⚠️'))]
    out.write('==== %s rc=%d\n%s\n%s\n' % (tag, r.returncode, '\n'.join(lines), r.stderr[-600:]))
    out.flush()
os.remove('tmp/x1128/spot/_old_reconcile_pia.py')
out.close()
print('ok')
