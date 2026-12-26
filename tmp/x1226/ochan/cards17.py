# -*- coding: utf-8 -*-
# 抜き打ち17件の今のカードを短く出す（読むだけ）
import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
ev = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
K = ['一勝一敗', 'SLAPSLY', 'CHIYU', 'lynch.', '麗麗', 'ツインテールフェス', 'East Of Eden', '恐竜ラボ', '萩中音楽祭', 'オズの魔法使い',
     '安田章大', 'オン・パレード', 'オン★パレード', 'マセキ芸人コレクション', '15th', '桃月庵白酒', '寛平GM', 'ユナイテッドカップ']
print('カード', len(ev), '新着', sum(e.get('genre') == 'new' for e in ev))
for k in K:
    h = [e for e in ev if k.lower() in (str(e.get('artist')) + ' ' + str(e.get('name'))).lower()]
    if k == '15th': h = [e for e in h if 'うたの' in str(e.get('name')) + str(e.get('artist'))]
    if k == 'オズの魔法使い': h = [e for e in h if 'Dolly' in str(e.get('name')) + str(e.get('artist'))]
    print('#####', k, len(h))
    for e in h[:8]:
        print(e['id'], '|', str(e['artist'])[:160], '|', e['name'], '|', e.get('dateLabel'), '|', e.get('venue'), '|', e.get('prefecture'))
        for t in e['tickets'][:14]:
            print('    ', t.get('type'), '|', t.get('date'), '|', t.get('soldOut'), '|', str(t.get('url'))[-75:])
