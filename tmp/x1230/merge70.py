# -*- coding: utf-8 -*-
# 12/31 夜中：ツアーのカードと同じぴあのページだった1公演のカードを寄せる（枠・締切・印・行き先・会期・県・出演者が全部ツアー側にある組だけ）
#   python merge70.py          … 下見   ／ --apply … 鍵を取って書く
import datetime, glob, io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'; TODAY = str(datetime.date.today())
# 残す＝名前や出演者に意味がある・ツアーでない・配信・売り場が違う（理由は plan.md）
HOLD = {47081: 'ぴあシート', 65456: 'ぴあシート', 65457: 'ぴあシート', 65458: 'ぴあシート', 65459: 'ぴあシート', 70394: 'ぴあ貸切公演',
        49293: 'セット券', 61024: '出演者別', 61863: '出演者別', 61865: '出演者別', 61872: '出演者別', 61857: '出演者別',
        25959: '配信', 27089: '配信', 69755: '別の売り場', 6993: '公演名が違う', 51771: '期間ごとの券', 51772: '期間ごとの券', 51773: '期間ごとの券'}
def code(u):
    m = re.search(r'pia\.jp/.*?(?:eventCd|eventBundleCd|rlsCd)=(\w+)', u or ''); return m.group(1) if m else u
def eff(e, t): return code(t.get('url') or (e.get('links') or {}).get('pia'))
def key(t):
    m = re.search(r'（(\D*?)\s*((?:R9年\s*)?\d[^（）]*?)公演）', t['type'])
    return (m.group(1).strip() if m else '', m.group(2).strip() if m else '', t.get('date'), bool(t.get('soldout')), bool(t.get('saleEnded')), t.get('startDate') if (t.get('startDate') or '') > TODAY else None)
def head(t): return re.sub(r'（[^（）]*公演）.*$', '', t['type'])
def names(a): return {re.sub(r'[\s（(].*$', '', x) for x in re.split(r'[／/、]', a or '') if x.strip()}
def sq(x): return re.sub(r'\s', '', x or '')
def vlist(v):
    m = re.fullmatch(r'全国ツアー（(.*)）', v or ''); return m.group(1).split('／') if m else [] if v == '全国ツアー' else [v]
ADDV = {}
watch = set()
for f in glob.glob('tools/pickup_articles.json') + glob.glob('pickup*/pickup_articles.json'):
    watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
if AP:
    for _ in range(100):
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge70'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); X = {e['id']: e for e in E}; n0 = len(E)
    order = set(map(int, re.findall(r'\d+', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', s).group(1))))
    go, no = [], []
    for i, c, ok in json.load(io.open('tmp/x1230/pair70.json', encoding='utf-8')):
        if i not in X or c not in X: continue
        e, T = X[i], X[c]; why = []
        if i in HOLD: why.append(HOLD[i])
        if i in watch: why.append('記事が指している')
        if i in order: why.append('新着')
        for t in e['tickets']:
            m = [x for x in T['tickets'] if key(x) == key(t)]
            if not m: why.append('枠がない ' + t['type']); continue
            m = [x for x in m if eff(T, x) == eff(e, t)]
            if not m: why.append('行き先が違う %s' % eff(e, t)); continue
            if head(t) not in {head(x) for x in m}: why.append('券の名前 %s ⇔ %s' % (head(t), head(m[0])))
        if (T.get('date') or '') < (e.get('date') or ''): why.append('ツアーの会期 %s が公演日 %s より前' % (T['date'], e['date']))
        p = set((e.get('prefecture') or '').split('・')) - {''}
        if T.get('prefecture') != '全国' and p - set((T.get('prefecture') or '').split('・')): why.append('県 %s ⇔ %s' % (e.get('prefecture'), T.get('prefecture')))
        v = names(e.get('artist')) - names(T.get('artist'))
        if v and not all(x in (T.get('artist') or '') for x in v): why.append('出演者がツアーにない %s' % sorted(v)[:6])
        g = {e['genre'], *(e.get('_extraGenres') or [])} - {T['genre'], *(T.get('_extraGenres') or [])}
        if g: why.append('ジャンル %s ⇔ %s' % (sorted(g), T['genre']))
        L, M = e.get('links') or {}, T.get('links') or {}
        lk = [k for k, x in L.items() if x and not M.get(k)]
        if lk: why.append('リンクの欄がない %s' % lk)
        vs = [x for x in vlist(e['venue']) if sq(x) not in sq(T['venue'])]
        if vs and not vlist(T['venue']): why.append('ツアーに会場の一覧がない')
        elif vs and not why: ADDV.setdefault(c, []).extend(x for x in vs if x not in ADDV.get(c, []))
        (no if why else go).append((i, c, why))
    for i, c, w in go: print('寄せる %d→%d %s ｜%s' % (i, c, X[i]['name'][:32], X[i]['dateLabel'][:34]))
    print()
    for i, c, w in no: print('残す %d→%d %s ｜%s' % (i, c, X[i]['name'][:28], ' ／ '.join(w)))
    for c, vs in ADDV.items():
        o = X[c]['venue']; assert re.fullmatch(r'全国ツアー（.*）', o), (c, o)
        X[c]['venue'] = o[:-1] + '／' + '／'.join(vs) + '）'; print('会場を写す', c, X[c]['name'][:20], vs)
    print('寄せる', len(go), '残す', len(no))
    if AP and go:
        D = {i for i, _, _ in go}; assert not D & {c for _, c, _ in go}
        R = [e for e in E if e['id'] not in D]; assert len(R) == n0 - len(D)
        new = s[:a] + C.dump(R, True, '\r\n') + s[z:]; C.check(s, new, R); assert '\r\r\n' not in new
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(new)
        io.open('logs/removed_%s.md' % TODAY, 'a', encoding='utf-8').write('\n## %s 夜中 ツアーのカードと同じぴあのページだった1公演のカード %d件（枠・締切・印・行き先はツアーのカードに全部ある）\n\n' % (TODAY, len(D))
            + ''.join('- id%d %s → id%d %s に寄せた %s\n' % (i, X[i]['name'], c, X[c]['name'], (X[i].get('links') or {}).get('pia') or X[i]['tickets'][0].get('url')) for i, c, _ in go))
        print('書いた', n0, '→', len(R))
finally:
    if AP: os.remove(LK)
