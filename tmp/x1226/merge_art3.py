# -*- coding: utf-8 -*-
# 12/26 記事につながっていて残した3組を1枚に（すちこ「まとめて」の残り）＝同じぴあの単独ページとまとめページ
#  引数なし＝見るだけ ／ --apply＝鍵の中で index.html と tools/pickup_articles.json を書く
import io, os, sys, re, time, json, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
LK = 'tmp/x1112/index.lock'; PA = 'tools/pickup_articles.json'
PAIR = {53851: 37803, 46030: 43012, 64155: 62021}


def run(h, pa):
    a, b, ev = C.locate(h); ev = copy.deepcopy(ev); B = {e['id']: e for e in ev}; log = []
    for o, k in PAIR.items():
        x, y = B[k], B[o]
        assert (x['name'], x['dateLabel'], x['venue'], x['genre']) == (y['name'], y['dateLabel'], y['venue'], y['genre']), (o, k)
        bu = y['links']['pia']; assert 'eventBundleCd=' in bu and 'eventCd=' in x['links']['pia']
        for e in (x, y):
            for t in e['tickets']:
                t.setdefault('url', e['links']['pia'])
        have = {(t['type'], t['date']) for t in x['tickets']}
        x['tickets'] += [t for t in y['tickets'] if (t['type'], t['date']) not in have]
        x['tickets'].sort(key=lambda t: (t['date'], t['type']))
        assert {(t['type'], t['date']) for t in x['tickets']} == have | {(t['type'], t['date']) for t in y['tickets']}
        x['links']['pia'] = bu
        log.append('- id=%d %s（%s）→ id%d に寄せた（枠 %d）／ %s' % (o, y['name'], y['dateLabel'], k, len(x['tickets']), bu))
        pa2, n = re.subn(r'(?m)^\s*%d,?\r?\n' % o, '', pa); assert n == 1; pa = pa2
    # いちばん後ろの番号を抜いた時の余りのカンマ
    pa = re.sub(r',(\s*\])', r'\1', pa)
    w = {i for z in json.loads(pa)['articles'] for i in z.get('watch') or []}
    assert not w & set(PAIR) and set(PAIR.values()) <= w
    ev2 = [e for e in ev if e['id'] not in PAIR]; assert len(ev2) == len(ev) - 3
    no = {int(x) for x in re.findall(r'\d+', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h).group(1))}
    assert not set(PAIR) & no
    new = h[:a] + C.dump(ev2, C.is_compact(h), '\r\n') + h[b:]
    assert C.locate(new)[2] == ev2 and '\r\r\n' not in new and new.rstrip().endswith('</html>')
    return new, pa, len(ev), len(ev2), log


got = False
if APPLY:
    for _ in range(20):
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_art3'); os.close(fd); got = True; break
        except FileExistsError:
            time.sleep(6)
    if not got:
        sys.exit('鍵が空かない')
try:
    new, pa, n0, n1, log = run(io.open('index.html', encoding='utf-8', newline='').read(), io.open(PA, encoding='utf-8', newline='').read())
    print(n0, '→', n1); print('\n'.join(log))
    if APPLY:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        io.open(PA, 'w', encoding='utf-8', newline='').write(pa)
        io.open('logs/removed_2026-12-26.md', 'a', encoding='utf-8').write('\n## 記事につながっていた3組も1枚に（tmp/x1226/merge_art3.py）\n' + '\n'.join(log) + '\n')
        print('書いた')
finally:
    if got:
        os.remove(LK)
