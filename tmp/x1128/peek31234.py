# -*- coding: utf-8 -*-
import io, json, subprocess, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import os
os.chdir('C:/Users/user/oshinavi')
import compact_events as C
cur = C.load(io.open('index.html', encoding='utf-8', newline='').read())
head = C.load(subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8'))
out = io.open('tmp/x1128/peek31234.txt', 'w', encoding='utf-8')
for tag, E in (('HEAD', head), ('今', cur)):
    for e in E:
        if e['id'] == 31234:
            out.write('== %s %s %s〜%s links=%s\n' % (tag, e.get('name'), e.get('startDate'), e.get('endDate'), e.get('links')))
            for t in e.get('tickets') or []:
                out.write('  %s\n' % json.dumps(t, ensure_ascii=False))
out.close()
print('ok')
