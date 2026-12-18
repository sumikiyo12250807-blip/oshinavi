# -*- coding: utf-8 -*-
# 12/18 おっちゃんの抜き打ちの名前のカードを並べる
import io, sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
K = ['半﨑美子', '半崎美子', '同じ春に', '原田真二', '玉木優', '絶唱覇者', 'イモ欽トリオ', '春爛漫京都', '沖仁', '岡本知高']
out = io.open('C:/Users/user/oshinavi/tmp/x1218/ochan_peek.txt', 'w', encoding='utf-8')
for e in E:
    t = (e.get('name') or '') + ' ' + (e.get('artist') or '')
    k = [x for x in K if x in t]
    if not k:
        continue
    if k[0] in ('沖仁', '岡本知高') and not re.search(r'軽井沢|府中|東京', (e.get('venue') or '') + (e.get('prefecture') or '')):
        continue
    out.write('##### %s %d %s ｜ %s ｜ %s ｜ %s ｜ %s\n' % (k[0], e['id'], e['name'][:40], e.get('artist', '')[:60], e.get('venue'), e.get('prefecture'), e.get('date')))
    out.write('  links ' + json.dumps({a: b for a, b in (e.get('links') or {}).items() if b and a != 'amazon'}, ensure_ascii=False) + '\n')
    for t in e.get('tickets') or []:
        out.write('  ' + json.dumps(t, ensure_ascii=False) + '\n')
out.close()
print('ok')
