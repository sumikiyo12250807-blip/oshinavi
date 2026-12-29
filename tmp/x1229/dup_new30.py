# -*- coding: utf-8 -*-
# 今夜の新しいカード（74033〜）と、同じ会期＋会場のカードが前からあるかを見る（読むだけ）
import io, os, re, sys, unicodedata
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
def k(s): return re.sub(r'[\s（）()「」・／/]', '', unicodedata.normalize('NFKC', s or '').lower())
def days(e): return set(re.findall(r'\d{4}年\d+月\d+日', e.get('dateLabel') or ''))
old = [e for e in E if e['id'] < 74033]
print('カード', len(E), '新着', sum(e.get('genre') == 'new' for e in E))
for e in E:
    if e['id'] < 74033: continue
    print('■', e['id'], e['name'][:50], '｜', e['dateLabel'][:60], '｜', e['venue'][:40])
    for o in old:
        same_day = days(e) & days(o)
        nm = k(e['name'])[:6]
        if same_day and (k(e['venue']) == k(o['venue']) or nm in k(o['name'] + o['artist'])):
            print('    ←', o['id'], o['name'][:50], '｜', o['dateLabel'][:50], '｜', [t['type'] for t in o['tickets']][:6])
        elif nm in k(o['name']) and (o.get('date') or '') >= '2026-12-30':
            print('    （名前だけ）', o['id'], o['name'][:40], '｜', o['dateLabel'][:50])
for i in (60601, 74057, 52442, 74045):
    e = next(x for x in E if x['id'] == i); print(i, e['links'].get('pia'), e['tickets'])
