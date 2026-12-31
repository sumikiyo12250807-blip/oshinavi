# -*- coding: utf-8 -*-
# 係2人の札＋同じ出演者のカードの札 → genre_found.json（あやふやな分は外す）
import io, json, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
J = lambda p: json.load(io.open('tmp/x1231/' + p, encoding='utf-8'))
F = {}
SKIP = {'70736', '65399'}   # 元の情報は解散したバンド／SCORE!! は同じ公演の別カードを見てから
for k, g in J('td_hit.json').items():
    if k not in SKIP: F[k] = {'genre': g, 'extra': ['jpop'] if g == 'idol' else [], 'source': 'OSHINAVI の同じ出演者のカードの札'}
for f in ('genre_A.json', 'genre_B.json'):
    for k, v in J(f).items():
        if k not in SKIP: F[k] = {'genre': v['genre'], 'extra': v.get('extra') or [], 'source': v['source']}
json.dump(F, io.open('tmp/x1231/genre_found.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(F), collections.Counter(v['genre'] for v in F.values()))
