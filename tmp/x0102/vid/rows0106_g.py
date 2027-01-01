# -*- coding: utf-8 -*-
# 1/6(月)発売のまとめの歌詞・字幕に使う行「HH:MM 名前／県（先行）」を時刻順に＝tmp/x1128/vid/rows1202.py の形
#   使い方：python rows1206.py owarai   （ジャンルは index.html の genre の札・カンマで複数）
import io, json, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
G = (sys.argv[1] if len(sys.argv) > 1 else 'owarai').split(',')
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
D = '2027-01-06'
OUTD = 'C:/Users/user/oshinavi/tmp/x0102/vid/'
PRE = re.compile(r'先行|プレリザーブ|プレオーダー|リザーブ|プリセール|プレセール|会員')
RES = re.compile(r'(?<!プ)リセール')


def pref(ty, e):
    m0 = re.match(r'(?:【[^】]*】)?(北海道|東京|大阪|愛知|福岡|岐阜|沖縄|宮城)\s*(?:SP|S|一般)', ty or '')
    if m0: return m0.group(1)
    ms = re.findall(r'（([^（）\s]+?) [^（）]*公演', ty or '')
    ms = [x for x in ms if not re.match(r'R?\d', x)]                 # 12/25 「R9年」は県ではない
    p = ms[-1] if ms else (e.get('prefecture') or '')
    return '・'.join(q[:-1] if q.endswith(('都', '府', '県')) and q != '京都' else q for q in p.split('・') if q)


rows = {}
for e in E:
    if (e.get('_genre') if e.get('genre') == 'new' else e.get('genre')) not in G:
        continue
    for t in e.get('tickets') or []:
        if t.get('startDate') != D or t.get('soldout') or t.get('saleEnded'):
            continue
        ty = t.get('type') or ''
        m = re.search(r'(\d{1,2}:\d{2})\s*発売', ty)
        tm = '%02d:%s' % (int(m.group(1).split(':')[0]), m.group(1).split(':')[1]) if m else ''
        name = (e.get('artist') or e.get('name') or '').split('／')[0].strip()
        name = re.sub(r'[（(][^（）()]*[）)]$', '', name).strip()
        pre = '（リセール）' if RES.search(ty) else ('（先行）' if PRE.search(ty) else '')
        k = (tm, name, pre)
        r = rows.setdefault(k, {'time': tm, 'name': name, 'artist': e.get('artist') or '', 'prefs': [], 'pre': pre, 'genre': e['genre'], 'ids': [], 'event': (e.get('name') or '')[:50], 'types': []})
        if e['id'] not in r['ids']:
            r['ids'].append(e['id'])
        if len(r['types']) < 3:
            r['types'].append(ty[:70])
        for q in pref(ty, e).split('・'):
            if q and q not in r['prefs']:
                r['prefs'].append(q)
out = []
for k in sorted(rows):
    r = rows[k]
    r['pref'] = '・'.join(r.pop('prefs'))
    out.append(r)
tag = '_'.join(G)
json.dump(out, io.open(OUTD + 'rows0106_%s.json' % tag, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
io.open(OUTD + 'rows0106_%s.txt' % tag, 'w', encoding='utf-8').write(
    '%d行\n' % len(out) + '\n'.join('%s %s／%s%s ｜%s id%s %s ｜出演 %s ｜%s' % (r['time'], r['name'], r['pref'], r['pre'], r['genre'], ','.join(map(str, r['ids'])), r['event'], r['artist'][:60], r['types'][0]) for r in out))
