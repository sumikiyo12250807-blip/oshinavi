# -*- coding: utf-8 -*-
# 宿のボタンの行き先：会場名にスペースがある分の「最後のかたまり」を数える（見るだけ）
import sys, io, json, re, collections
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
c = collections.Counter(); ex = {}
n = 0
for e in E:
    v = str(e.get('venue') or '').strip()
    if not v or re.search(r'全国ツアー|／|/|、|配信|オンライン|Zaiko Live|Streaming|未定|各地', v, re.I):
        continue
    v = re.sub(r'[（(][^）)]*[）)]\s*$', '', v).strip()
    if ' ' in v or '　' in v:
        n += 1
        tail = re.split(r'[ 　]+', v)[-1]
        c[tail] += 1; ex.setdefault(tail, v)
print('スペースあり', n, '種類', len(c))
for t, k in c.most_common(80):
    print(k, t, '|', ex[t])
