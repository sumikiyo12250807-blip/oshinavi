# 同じカードの中で、同じ受付が「〜締切」と「発売〜締切」の2つ並んでいる物を数える（見るだけ）
import io, re, sys
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
T = '2027-01-01'
def key(t):
    x = re.sub(r'[＊●]', '', t['type']); i = x.rfind('）')
    return x[:i + 1] if i > 0 else None
def url(e, t):
    return t.get('url') or (e.get('links') or {}).get('pia')
hit = []
for e in E:
    g = {}
    for t in e.get('tickets') or []:
        if (t.get('date') or '') < T: continue
        k = key(t)
        if k: g.setdefault((k, t['date'], url(e, t)), []).append(t)
    for k, v in g.items():
        if len(v) > 1:
            tails = [t['type'][t['type'].rfind('）') + 1:] for t in v]
            end = {(re.search(r'〜(?:R\d+年 )?(\d+/\d+ \d+:\d+)$', x) or [None, None])[1] for x in tails}
            if len(end) == 1 and None not in end: hit.append((e['id'], e['name'][:30], k[0], tails, [bool(t.get('soldout')) for t in v], k[2]))
print(len(hit), '組／カード', len({h[0] for h in hit}))
for h in hit[:60]: print(h)
