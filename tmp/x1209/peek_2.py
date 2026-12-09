# -*- coding: utf-8 -*-
import io, sys, json, subprocess
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os_ = __import__('os'); os_.chdir('C:/Users/user/oshinavi')
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
H = {e['id']: e for e in C.load(subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8'))}
o = io.open('tmp/x1209/peek_2.txt', 'w', encoding='utf-8')
for i in (55696, 55864):
    o.write('=== %d 今\n%s\n=== HEAD\n%s\n' % (i, json.dumps({k: E[i].get(k) for k in ('date', 'endDate', 'dateLabel', 'tickets')}, ensure_ascii=False, indent=0),
                                               json.dumps({k: H[i].get(k) for k in ('date', 'endDate', 'dateLabel', 'tickets')}, ensure_ascii=False, indent=0)))
o.close()
print('ok')
