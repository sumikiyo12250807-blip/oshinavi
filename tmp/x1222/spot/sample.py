# -*- coding: utf-8 -*-
# 12/22 抜き打ち：振り分け済み・買える枠ありからランダム30件 → 15件ずつ2組（seed 12222026・ZAIKO・livePocket は外す）
import io, json, os, random, sys
root = 'C:/Users/user/oshinavi/'
sys.path.insert(0, root + 'tools')
import compact_events as C
TODAY = '2026-12-22'
os.makedirs(root + 'tmp/x1222/spot', exist_ok=True)
E = C.load(io.open(root + 'index.html', encoding='utf-8', newline='').read())
def urls(e):
    return ' '.join(t.get('url') or '' for t in e.get('tickets') or []) + ' ' + ' '.join(str(v) for v in (e.get('links') or {}).values())
pool = [e for e in E if e.get('genre') != 'new' and (e.get('date') or '') >= TODAY
        and any((t.get('date') or '') >= TODAY and not t.get('soldout') for t in e.get('tickets') or [])
        and 'zaiko.io' not in urls(e) and 'livepocket' not in urls(e)]
random.seed(12222026)
pick = random.sample(pool, 30)
KEEP = ('id', 'artist', 'name', 'date', 'dateLabel', 'dateText', 'venue', 'prefecture', 'genre', 'extraGenres', 'links', 'tickets')
for g in range(2):
    part = [{k: e.get(k) for k in KEEP if k in e} for e in pick[g * 15:(g + 1) * 15]]
    json.dump(part, io.open(root + f'tmp/x1222/spot/sample_{g + 1}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
io.open(root + 'tmp/x1222/spot/ids.txt', 'w', encoding='utf-8').write(f'母数 {len(pool)}\n' + '\n'.join(f'{e["id"]} {e.get("name")}' for e in pick))
src = io.open(root + 'tmp/x1221/spot/brief.md', encoding='utf-8').read()
io.open(root + 'tmp/x1222/spot/brief.md', 'w', encoding='utf-8').write(src.replace('x1221', 'x1222').replace('12/21', '12/22'))
print('母数', len(pool))
