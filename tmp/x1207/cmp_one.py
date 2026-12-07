# -*- coding: utf-8 -*-
import io, json, os, re, subprocess
os.chdir('C:/Users/user/oshinavi')
def ev(text, ids):
    E = json.loads(re.search(r'  const EVENTS = (\[.*?\]);', text, re.S).group(1))
    return {e['id']: e for e in E if e['id'] in ids}
ids = {36535, 43388, 56903, 40449}
h = ev(subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8'), ids)
n = ev(io.open('index.html', encoding='utf-8').read(), ids)
w = io.open('tmp/x1207/cmp_one.txt', 'w', encoding='utf-8')
for i in sorted(ids):
    w.write('### %d\nHEAD\n' % i)
    for t in h[i].get('tickets', []):
        w.write('  %s\n' % json.dumps(t, ensure_ascii=False))
    w.write('NOW\n')
    for t in n[i].get('tickets', []):
        w.write('  %s\n' % json.dumps(t, ensure_ascii=False))
w.close()
print('ok')
