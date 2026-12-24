# -*- coding: utf-8 -*-
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
for i in (70756, 70755, 69355, 71021, 70378, 70379, 38721, 71544, 71545, 71546, 71547, 65682, 58922, 71208, 70722, 68113, 67463, 67571, 71725):
    e = E[i]
    print('■', i, e.get('genre'), '|', e.get('artist'), '|', e.get('name'), '|', e.get('dateLabel'), '|', e.get('venue'), '|', e.get('prefecture'))
    for t in e.get('tickets') or []:
        print('   ', t.get('startDate'), t.get('type'), '売切' if t.get('soldout') else '', t.get('url') or '')
