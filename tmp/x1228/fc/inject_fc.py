# -*- coding: utf-8 -*-
# 11/25 夜 すちこ「各ファンクラブもみられるのがあったらのせて」（memory project_fc_presale_public）
#  公開ページに受付期間がある FC 先行（受付中・これから）を新着へ。2人の係（A・B）と別の係の読み直しで受付期間・公演日が一致した分だけ。
#  枠名＝「ファンクラブ先行（会員限定・〇〇）」／飛び先＝受付期間が書いてある公式ページ／ジャンルは付けない（朝すちこに聞く）
#  当たった人だけが申し込める上の席・付け足しの抽選、会場やモバイルの会員先行、終わりの日が無い受付は入れない
#  python inject_fc.py <data.json> [--apply]
import io, json, os, re, sys, time, datetime, subprocess
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import compact_events as C
W = '月火水木金土日'
def md(d, now_year=2026):
    y, m, dd = map(int, d.split('-'))
    return ('R9年 ' if y == 2027 else '') + '%d/%d' % (m, dd)
def jp(d):
    x = datetime.date.fromisoformat(d)
    return '%d年%d月%d日(%s)' % (x.year, x.month, x.day, W[x.weekday()])
def tm(s):
    d, h = s.split(' ')
    return md(d) + ' ' + h
def build(t):
    shows = sorted(t['shows'], key=lambda s: s['date'])
    prefs = list(dict.fromkeys(s['pref'] for s in shows))
    venues = list(dict.fromkeys(s['venue'] for s in shows))
    first, last = shows[0]['date'], shows[-1]['date']
    if first == last:
        rng = md(first)
    elif first[:4] == last[:4]:
        rng = md(first) + '〜' + md(last).replace('R9年 ', '')
    else:
        rng = md(first) + '〜' + md(last)
    lab = '%s %s公演' % ('・'.join(prefs), rng)
    tickets = []
    for w in t['windows']:
        s, e = w['start'], w['end']
        if s[:10] <= datetime.date.today().isoformat():
            when = '〜' + tm(e)
        else:
            when = '%s発売 〜%s' % (tm(s), tm(e))
        lb = lab
        if w.get('shows'):
            ws = sorted(w['shows'], key=lambda q: q['date']); d0, d1 = ws[0]['date'], ws[-1]['date']
            lb = '%s %s公演' % ('・'.join(dict.fromkeys(q['pref'] for q in ws)), md(d0) if d0 == d1 else md(d0) + '〜' + md(d1).replace('R9年 ', ''))
        tickets.append({'type': 'ファンクラブ先行（会員限定・%s）（%s）%s' % (w['fc'], lb, when),
                        'date': e[:10], 'startDate': s[:10], 'url': t['url']})
    return {
        'artist': t['artist'], 'name': t['name'], 'date': last,
        'dateLabel': jp(first) + ('' if first == last else '〜' + jp(last)) + (' ' + '・'.join(prefs) if len(prefs) > 1 else ''),
        'venue': venues[0] if len(venues) == 1 else '全国ツアー（%s）' % '／'.join(venues),
        'prefecture': '・'.join(prefs), 'genre': 'new', '_genre': '', '_extraGenres': [], '_srcgenre': 'fc:', 'price': None,
        'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': t['url']},
        'tickets': tickets, 'verified': True, 'verifiedAt': datetime.date.today().isoformat(), '_fcSource': t['url'],
    }
data = json.load(io.open(sys.argv[1], encoding='utf-8'))
apply = '--apply' in sys.argv
NEW = [build(t) for t in data]
for n in NEW:
    print('●', n['artist'], '｜', n['name'], '｜', n['dateLabel'], '｜', n['venue'][:40], '｜', n['prefecture'])
    for k in n['tickets']:
        print('   ', k['type'], '｜締切', k['date'], '｜開始', k['startDate'])
if not apply:
    sys.exit()
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'inject_fc'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
ids = []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    nid = max(e['id'] for e in E)
    for n in NEW:
        if any(n['_fcSource'] == (e.get('links') or {}).get('official') for e in E):
            print('もうある', n['name']); continue
        nid += 1; n['id'] = nid; ids.append(nid)
        E.append({'id': nid, **n})
    a, b, _ = C.locate(text)
    nl = '\r\n' if '\r\n' in text[:5000] else '\n'
    text = text[:a] + C.dump(E, comp, nl) + text[b:]
    if ids:
        mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
        body = mo.group(1).rstrip()
        text = text[:mo.start(1)] + (body + ',' if body else '') + ','.join(map(str, ids)) + text[mo.end(1):]
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('足した id', ids)
json.dump(ids, io.open(sys.argv[1].replace('.json', '_ids.json'), 'w'))
