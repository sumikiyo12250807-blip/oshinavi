# -*- coding: utf-8 -*-
# 12/29 同じ公演がぴあの「まとめページ」A と「1公演のページ」B の2枚に分かれている組を1枚に（A に寄せる）
#  pair_check.txt の「同じ」（売り場で公演の番号が同じと確かめた組）のうち、枠が全部同じ／片方がもう片方を含む組だけ
#  決まり＝feedback_unsure_merge_list_as_vendor（11/30「同じイベントはまとめる・同じ表記ならまとめて」）・4634/4635 の前例
#  B の公演ページの URL は A の枠に移す（集めが同じ公演をまた新着に入れないように）。--apply で書く
import collections, glob, io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
LK = 'tmp/x1112/index.lock'
NM = ['']
_n = lambda z: re.sub(r'[～〜~\s　]', '', z)
def key(t):
    ty = t.get('type') or ''
    for w in re.findall(r'【([^】]*)】', ty):
        if any(_n(w) == _n(x) for x in re.findall(r'[【〈]([^】〉]*)[】〉]', NM[0])): ty = ty.replace('【%s】' % w, '')
    return (ty, t.get('date'))
def flags(t): return tuple(bool(t.get(k)) for k in ('soldout', 'saleEnded', 'presaleEnded', 'saleUntilSoldOut', 'saleEndUnknown'))
def cd(u): return re.findall(r'eventCd=(\w+)', u or '')
watch = set()
for f in glob.glob('**/pickup_articles.json') + glob.glob('pickup_articles.json') + glob.glob('tools/pickup_articles.json') + glob.glob('pickup/pickup_articles.json'):
    watch |= {int(x) for x in re.findall(r'(?<!\d)(\d{2,6})(?!\d)', io.open(f, encoding='utf-8').read())}
pairs = [tuple(map(int, m)) for m in re.findall(r'(?m)^同じ｜(\d+) ← (\d+)｜', io.open('tmp/x1228/pair_check.txt', encoding='utf-8').read())]
if APPLY:
    t0 = time.time()
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge18'); os.close(fd); break
        except FileExistsError:
            assert time.time() - t0 < 50, '鍵がふさがっている'
            time.sleep(3)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    m = re.search(r'const\s+EVENTS\s*=\s*(\[)', text)
    E, end = json.JSONDecoder().raw_decode(text, m.start(1))
    by = {e['id']: e for e in E}
    used = collections.Counter(x for p in pairs for x in p)
    done, skip = [], []
    for a, b in pairs:
        A, B = by.get(a), by.get(b)
        why = None
        NM[0] = ((A or {}).get('name') or '') + ((B or {}).get('name') or '')
        if not A or not B: why = 'もうない'
        elif used[a] > 1 or used[b] > 1: why = '3枚以上が関わる'
        elif 'new' in (A['genre'], B['genre']): why = '新着'
        elif a in watch or b in watch: why = '記事につながる'
        elif 'eventBundleCd' not in (A['links'].get('pia') or ''): why = 'A がまとめページでない'
        else:
            KA, KB = [key(t) for t in A['tickets']], [key(t) for t in B['tickets']]
            if len(set(KA)) != len(KA) or len(set(KB)) != len(KB): why = '同じ文字の枠が2つある'
            elif not (set(KA) <= set(KB) or set(KB) <= set(KA)): why = '枠が違う'
            else:
                TA = {key(t): t for t in A['tickets']}
                for t in B['tickets']:
                    x = TA.get(key(t))
                    if x and flags(x) != flags(t): why = '印が違う'
                    if x and x.get('startDate') and t.get('startDate') and x['startDate'] != t['startDate']: why = '発売日が違う'
                    if x and x.get('url') and t.get('url') and x['url'] != t['url']: why = '枠の行き先が違う'
                for k in ('venue', 'prefecture', 'dateLabel'):
                    if sorted(re.split(r'[・／ ]', A.get(k) or '')) != sorted(re.split(r'[・／ ]', B.get(k) or '')): why = why or '%s が違う' % k
                for k, v in B['links'].items():
                    if v and k not in ('pia', 'amazon') and A['links'].get(k) and A['links'][k] != v: why = '%s のリンクが違う' % k
        if why: skip.append((a, b, why, (A or B or {}).get('name'))); continue
        bu = B['links'].get('pia') or ''
        for t in B['tickets']:
            u = t.get('url') or (bu if cd(bu) else '')
            x = TA.get(key(t))
            if x is None:
                n = dict(t)
                if u: n['url'] = u
                A['tickets'].append(n)
            else:
                if u and not x.get('url'): x['url'] = u
                for k in ('startDate', 'soldoutSince', 'saleEndedSince', 'presaleEndedSince'):
                    if t.get(k) and not x.get(k): x[k] = t[k]
        for k, v in B['links'].items():
            if v and not A['links'].get(k): A['links'][k] = v
        norm = lambda z: re.sub(r'[\s　]|[（(][^（）()]*[）)]', '', z).lower()
        add = [z for z in re.split('／', B.get('artist') or '') if z and norm(z) and norm(z) not in norm((A.get('artist') or '') + (A.get('name') or ''))]
        add = [z for z in add if norm(z) not in norm(B.get('name') or '')]
        if add: A['artist'] = '／'.join([A['artist']] + add if A.get('artist') else add); print('   出演者を移す', a, add)
        left = set(cd(json.dumps(B))) - set(cd(json.dumps(A)))
        assert not left, (a, b, left)
        done.append((a, b, B['name'], bu, len(B['tickets'])))
    print('記事につながる番号', len(watch)); print('まとめる', len(done), '組 / 触らない', len(skip), dict(collections.Counter(x[2] for x in skip)))
    for x in done: print('  ', x[0], '←', x[1], x[2][:50])
    print('--- 触らない')
    for x in skip: print('  ', x)
    if APPLY and done:
        gone = {x[1] for x in done}
        n0 = len(E)
        E2 = [e for e in E if e['id'] not in gone]
        assert len(E2) == n0 - len(gone)
        nl = '\r\n' if '\r\n' in text[:5000] else '\n'
        body = '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in E2) + '\n]'
        new = text[:m.start(1)] + body.replace('\n', nl) + text[end:]
        mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', new)
        assert mo and not (gone & {int(x) for x in re.findall(r'\d+', mo.group(1))})
        io.open('tmp/x1229/index.html.bak_1229_merge18', 'w', encoding='utf-8', newline='').write(text)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        assert len(C.load(io.open('index.html', encoding='utf-8', newline='').read())) == len(E2)
        with io.open('logs/removed_2026-12-29.md', 'a', encoding='utf-8') as f:
            f.write('\n## 2026-12-29 同じ公演の2枚を1枚に（ぴあのまとめページの方に寄せた・枠は残っている） %d件\n\n' % len(done))
            f.writelines('- id%d %s → id%d に寄せた｜%s\n' % (x[1], x[2], x[0], x[3]) for x in done)
        print('書いた', n0, '→', len(E2))
finally:
    if APPLY: os.remove(LK)
