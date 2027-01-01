# 県が空のカードに県を入れる：①売り場のページの住所（pref_addr.json）②同じ会場名のほかのカード2枚以上が全部同じ県。 見るだけ／--apply で鍵の中で書く
import collections, io, json, os, re, sys, time, unicodedata
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
SKIP = {60835 * 0}
nz = lambda v: re.sub(r'[\s　（）()・･\-－‐]', '', unicodedata.normalize('NFKC', v or '')).lower()
def plan(E):
    by = {e['id']: e for e in E}; A = {r[0]: (r[1], r[3]) for r in json.load(open('tmp/x0101/pref_addr.json', encoding='utf-8'))}; M = collections.defaultdict(collections.Counter)
    for e in E:
        p = e.get('prefecture') or ''
        if p and '・' not in p and '／' not in (e.get('venue') or ''): M[nz(e.get('venue'))][p] += 1
    P = {}
    for i, (v, p) in A.items():
        e = by.get(i)
        if not e or e.get('prefecture'): continue
        m = M.get(nz(e.get('venue')), {})
        if p and m and set(m) != {p}: print('⚠️食いちがい', i, v, p, dict(m)); continue
        if p: P[i] = (p, '住所', v)
        elif len(nz(v)) >= 4 and len(m) == 1 and sum(m.values()) >= 2: P[i] = (next(iter(m)), '同じ会場%d枚' % sum(m.values()), v)
    return P, by, A
if '--apply' not in sys.argv:
    P, by, A = plan(C.load(io.open('index.html', encoding='utf-8', newline='').read())); print('入れる', len(P), '／残り', sum(1 for i in A if i in by and not by[i].get('prefecture') and i not in P))
    c = collections.Counter((v, p, w) for p, w, v in P.values())
    for (v, p, w), n in sorted(c.items()):
        if w != '住所': print(n, v, '→', p, w)
    print('残り', collections.Counter(A[i][0] for i in A if i in by and not by[i].get('prefecture') and i not in P).most_common(60))
else:
    LK = 'tmp/x1112/index.lock'
    for _ in range(100):
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pref_fill'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が取れない')
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); P, by, A = plan(E)
        for i, (p, w, v) in P.items(): by[i]['prefecture'] = p
        a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]; assert C.load(out) == E and '\r\r\n' not in out
        io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html'); print('書いた', len(P))
    finally: os.remove(LK)
