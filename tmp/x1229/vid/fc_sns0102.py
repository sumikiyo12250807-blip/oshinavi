# -*- coding: utf-8 -*-
import sys, io, json, re, datetime
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as ce
ev = ce.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in ev}
out = io.open(R + 'tmp/x1229/vid/fc_sns0102.txt', 'w', encoding='utf-8')
def p(*a): print(*a, file=out)
D = '2027-01-02'
p('曜日', datetime.date(2027, 1, 2).strftime('%A'))
try:
    import jpholiday; p('祝日', jpholiday.is_holiday_name(datetime.date(2027, 1, 2)))
except Exception as x: p('jpholidayなし', x)
def brief(e): return {k: v for k, v in e.items() if k not in ('tickets', 'description')}
def t11(e): return [t for t in e.get('tickets', []) if str(t.get('startDate', '')).startswith(D)]
p('例', json.dumps(by[70068], ensure_ascii=False)[:1500])
rowids = set()
for k in 'op':
    p('\n######## 動画', k)
    for r in json.load(io.open(R + 'tmp/video/matome0102%s/rows_pick.json' % k, encoding='utf-8'))['rows']:
        p('\n==', r['time'], r['pre'], r['name'][:60])
        for i in r['ids']:
            rowids.add(i)
            e = by.get(i)
            if not e: p('  カードなし', i); continue
            full = len(r['ids']) < 3 or True
            p('  ', i, e.get('genre'), e.get('genres'), '|', e.get('name'), '|', e.get('artist'), '|', e.get('venue'))
            for t in e['tickets']:
                p('      ', '★' if t in t11(e) else '  ', {a: b for a, b in t.items() if a != 'url'} if full else t.get('type'))
NAMES = ['見取り図', 'トット', 'COWCOW', 'アイラブ地球', 'ワタナベお笑い', '全脳杯', 'ダイタク', 'Dressing', '部屋BAND', 'きのホ', 'P1QUE', 'sacra', 'Badger']
p('\n######## 名前ごとの 1/2 発売の枠')
for n in NAMES:
    p('\n--', n)
    for e in ev:
        s = str(e.get('name', '')) + ' ' + str(e.get('artist', ''))
        if n in s:
            for t in t11(e): p('  ', e['id'], '' if e['id'] in rowids else '【動画の行にない】', t.get('type'), '|', str(e.get('artist'))[:110])
p('\n######## 1/2発売で動画にないカード（お笑い・jpop・idol系）')
for e in ev:
    g = str(e.get('genre')) + str(e.get('genres'))
    if e['id'] not in rowids and t11(e) and re.search('owarai|jpop|idol|musicetc|rakugo', g):
        p('  ', e['id'], g, str(e.get('name'))[:50], '|', str(e.get('artist'))[:50], '|', [t.get('type') for t in t11(e)][:3])
out.close()
