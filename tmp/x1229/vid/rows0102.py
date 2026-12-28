# -*- coding: utf-8 -*-
# 1/2 発売の行（お笑い／J-POP・アイドル・声優ほか）を登録から出す（読むだけ）
import json, os, re, collections
os.chdir('C:/Users/user/oshinavi')
s = open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
R = []
for e in E:
    for t in e['tickets']:
        ty = t.get('type') or ''
        if re.search(r'(?<![\d/])1/2(?:\([^)]*\))? ?(?:(\d{1,2}:\d\d))? ?発売', ty) or t.get('startDate') == '2027-01-02':
            R.append((e, t))
c = collections.Counter(e.get('_genre') or e['genre'] for e, t in R)
print(len(R), dict(c))
for g in c:
    print('##', g)
    for e, t in R:
        if (e.get('_genre') or e['genre']) == g:
            print(' ', e['id'], '|', (e.get('artist') or '')[:90], '|', e['name'][:60], '|', e['prefecture'], '|', t['type'], '|', 'start', t.get('startDate'), '|', '売切' if t.get('soldout') else '')
