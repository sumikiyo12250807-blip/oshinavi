# -*- coding: utf-8 -*-
# 51549・61872 の枠を HEAD と今で並べる
import io, json, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
import os; os.chdir('C:/Users/user/oshinavi')
def ev(s):
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    return {e['id']: e for e in json.JSONDecoder().raw_decode(s[i:])[0]}
h = ev(subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True, text=True, encoding='utf-8').stdout)
n = ev(io.open('index.html', encoding='utf-8').read())
for i in (51549, 61872):
    for tag, E in (('HEAD', h), ('今', n)):
        print('==', i, tag)
        for t in E[i]['tickets']:
            print('  ', t.get('type'), '|', t.get('startDate'), t.get('date'), t.get('soldOut'), t.get('status'), (t.get('url') or '')[-40:])
