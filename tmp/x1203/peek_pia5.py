# -*- coding: utf-8 -*-
# 名前で見つかった5公演の OSHINAVI のカード（会場・公演日・枠）を出して、ぴあの公演と同じかを見る
import io, os, sys, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
o = io.open('tmp/x1203/peek_pia5.txt', 'w', encoding='utf-8')
W = {'さだ工務店 ぴあ=R9 1/22 Zepp DiverCity': [3477, 29168], '東西狂言会 ぴあ=R9 1/7 岡山 ハレノワ': [55133],
     'Brand New Musical Concert ぴあ=12/24 東京オペラシティ（先行抽選）': [30871], '落語教育委員会 ぴあ=R9 3/24 かめありリリオ': [45470],
     '東京グランド花月 ぴあ=R9 2/16〜2/21 IMM THEATER': [43376, 43377, 43378, 43379, 43380]}
for k, ids in W.items():
    o.write('##### %s\n' % k)
    for i in ids:
        e = E.get(i)
        if not e:
            o.write('  %s 無い\n' % i); continue
        o.write('  %s %s｜%s｜%s %s〜%s｜genre %s\n' % (i, e.get('name'), e.get('venue'), e.get('prefecture'), e.get('startDate', ''), e.get('date'), e.get('genre')))
        for t in e.get('tickets', []):
            o.write('     %s %s %s\n' % (t.get('type'), t.get('date'), (t.get('url') or '')[:70]))
o.close()
print('ok')
