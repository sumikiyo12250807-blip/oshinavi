# -*- coding: utf-8 -*-
# 12/25 22時すぎ すちこ「１まとめて２外して」
#  ① 名前・会期・会場が同じで、ぴあの「公演1つのページ」と「まとめページ」が別カードになっている組を1枚に
#     （片方の枠がもう片方に全部ある組だけ。ぴあの公演番号が両方とも単独で違う組・TIGET・CoRich・FC は回が違うかもしれない＝触らない）
#  ② 65236 衛星とカラテアの投票ページ（入場券ではない）を外す
#  使い方：見るだけ＝引数なし ／ --apply（鍵の中で書く）
import io, os, sys, re, time, json, unicodedata, collections
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
LK = 'tmp/x1112/index.lock'
k = lambda s: re.sub(r'[\W_]+', '', unicodedata.normalize('NFKC', s or '').lower())
span = lambda s: tuple(re.findall(r'\d{4}年\d+月\d+日', s or ''))
VK = ('pia', 'eplus', 'fany', 'rakuten', 'tiget', 'ticketpay', 'ticketdive', 'official')
def ven(v):
    m = re.search(r'全国ツアー（(.*)）$', v or '')
    return tuple(sorted(k(x) for x in (m.group(1) if m else (v or '')).split('／')))
def defurl(e):
    l = e.get('links') or {}
    return next((l[v] for v in VK if l.get(v)), None)
turl = lambda e, t: t.get('url') or defurl(e) or ''
ispia = lambda u: 't.pia.jp' in u
bun = lambda u: 'eventBundleCd=' in u
key = lambda t: (t['type'], t['date'])
FL = ('soldout', 'saleEnded', 'saleUntilSoldOut', 'saleEndUnknown')
flags = lambda t: tuple(t.get(f) or None for f in FL)

def same(ua, ub):
    """同じ枠と言える飛び先か＝同じURL、または ぴあの単独ページとまとめページ"""
    return ua == ub or (ispia(ua) and ispia(ub) and bun(ua) != bun(ub))

def fit(small, big):
    """small の枠が全部 big にあり、飛び先も同じ枠と言えて、印も同じ"""
    for t in small['tickets']:
        c = [b for b in big['tickets'] if key(b) == key(t) and same(turl(small, t), turl(big, b))]
        if not c:
            return '飛び先が別の公演番号'
        if not any(flags(b) == flags(t) for b in c):
            return '売り切れなどの印が違う'
    return ''

def run(h):
    a, b, ev = C.locate(h)
    watch = set()
    for x in json.load(io.open('tools/pickup_articles.json', encoding='utf-8'))['articles']:
        watch.update(x.get('watch') or [])
    g = collections.defaultdict(list)
    for e in ev:
        if e['genre'] != 'new' and e['genre'] not in ('sports', 'baseball', 'soccer') and span(e['dateLabel']):
            g[(k(e['name']), span(e['dateLabel']), ven(e['venue']))].append(e)
    T = lambda e: {key(t) for t in e['tickets']}
    drop, log, held = {}, [], []
    for v in g.values():
        pool = list(v)
        for x in sorted(v, key=lambda e: (len(e['tickets']), -e['id'])):
            if x not in pool or not x['tickets']:
                continue
            for y in sorted((y for y in pool if y is not x and T(x) <= T(y)), key=lambda e: (len(e['tickets']), -e['id'])):
                why = fit(x, y)
                if why or (x['id'] in watch and y['id'] in watch):
                    held.append('%d %s ＋ %d ｜ %s' % (x['id'], x['name'][:40], y['id'], why or '両方が記事につながっている'))
                    continue
                # 残す側＝記事につながる方 → 番号の小さい方
                base, oth = sorted((x, y), key=lambda e: (e['id'] not in watch, e['id']))
                wide = max((base, oth), key=lambda e: (len(e['tickets']), len(e['dateLabel'])))
                for e in (base, oth):
                    for t in e['tickets']:
                        t['url'] = turl(e, t)
                n0 = len(base['tickets']); u0 = {key(t) for t in base['tickets']} | {key(t) for t in oth['tickets']}
                lost = []
                for t in oth['tickets']:
                    c = [b2 for b2 in base['tickets'] if key(b2) == key(t) and same(b2['url'], t['url'])]
                    if c:
                        lost.append(t['url'])
                    else:
                        base['tickets'].append(dict(t))
                base['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
                assert {key(t) for t in base['tickets']} == u0
                bl = base.setdefault('links', {})
                urls = [e['links'].get('pia') for e in (base, oth)] + [t['url'] for e in (base, oth) for t in e['tickets']]
                bu = next((u for u in urls if u and ispia(u) and bun(u)), None)
                for q, u in oth['links'].items():
                    if u and not bl.get(q):
                        bl[q] = u
                if bu:
                    bl['pia'] = bu          # まとめページを売り場のボタンに（番号が残る＝朝の収集で同じカードがまた入らない）
                if wide is oth:
                    for f in ('dateLabel', 'venue', 'prefecture'):
                        if oth.get(f):
                            base[f] = oth[f]
                if k(base['artist']) == k(base['name']) and k(oth['artist']) != k(oth['name']):
                    base['artist'] = oth['artist']
                ex = list(base.get('extraGenres') or [])
                for q in [oth['genre']] + list(oth.get('extraGenres') or []):
                    if q and q != base['genre'] and q not in ex:
                        ex.append(q)
                if ex:
                    base['extraGenres'] = ex
                drop[oth['id']] = base['id']; pool.remove(oth)
                log.append('- id=%d %s（%s）→ id%d に寄せた（枠 %d→%d）／ %s' % (oth['id'], oth['name'][:60], oth['dateLabel'], base['id'], n0, len(base['tickets']), defurl(oth)))
                break
    vote = [e for e in ev if e['id'] == 65236]
    assert len(vote) == 1 and '投票ページ' in vote[0]['name'] and all('投票ページ' in t['type'] for t in vote[0]['tickets'])
    ev2 = [e for e in ev if e['id'] not in drop and e['id'] != 65236]
    assert len(ev2) == len(ev) - len(drop) - 1
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h)
    assert not ({str(i) for i in drop} | {'65236'}) & {x.strip() for x in mo.group(1).split(',')}
    new = h[:a] + C.dump(ev2, C.is_compact(h), '\r\n') + h[b:]
    _, _, back = C.locate(new)
    assert back == ev2 and '\r\r\n' not in new and new.rstrip().endswith('</html>')
    return new, ev, ev2, drop, log, held, vote[0]

got = False
if APPLY:
    for _ in range(20):
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge189'); os.close(fd); got = True; break
        except FileExistsError:
            time.sleep(6)
    if not got:
        sys.exit('鍵が空かない')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    new, ev, ev2, drop, log, held, vote = run(h)
    io.open('tmp/x1225/merge189.txt', 'w', encoding='utf-8').write('まとめる %d枚\n' % len(drop) + '\n'.join(log) + '\n\n残す\n' + '\n'.join(held))
    # もう一度あたると0枚か
    k2 = collections.Counter(key(t) + (k(e['name']),) for e in ev for t in e['tickets'])
    k3 = collections.Counter(key(t) + (k(e['name']),) for e in ev2 for t in e['tickets'])
    miss = [x for x in k2 if x not in k3 and '投票ページ' not in x[0]]
    print('カード', len(ev), '→', len(ev2), '／まとめた', len(drop), '／残した', len(held), '／消えた枠の種類', len(miss), miss[:3])
    print('追加ジャンルの欄', sum('extraGenres' in e for e in ev), sum('_extraGenres' in e for e in ev))
    if APPLY:
        assert not miss, '枠が消える'
        io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        io.open('logs/removed_2026-12-25.md', 'a', encoding='utf-8').write(
            '\n## 同じ公演の2枚を1枚に（12/25 夜 すちこ「まとめて」・tmp/x1225/merge189.py）%d枚\n' % len(log) + '\n'.join(log) +
            '\n\n## 入場券ではない投票ページを外した（12/25 夜 すちこ「外して」）\n- id=65236 %s（%s）／ %s\n' % (vote['name'], vote['dateLabel'], defurl(vote)))
        print('書いた')
finally:
    if got:
        os.remove(LK)
