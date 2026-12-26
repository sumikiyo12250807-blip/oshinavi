# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち：公式サイトだけ読む（売り場は 0:30 から）。サイトごとに1本・同時に・1つ25秒で切る。読むだけで index.html は触らない
import io, os, re, html, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
O = 'C:/Users/user/oshinavi/tmp/x1226/ochan/off/'
os.makedirs(O, exist_ok=True)
S = {
 'niigata': ['https://www.sunrisehokuriku.co.jp/event/11918'],
 'twintail': ['https://shibuya-o.com/nest/schedule/' + urllib.parse.quote('ツインテールフェス2027') + '/'],
 'kyoryu': ['https://www.ctv.co.jp/kyoryulabo/venue/obihiro/', 'https://www.ctv.co.jp/kyoryulabo/venue/sapporo/'],
 'haginaka': ['https://haginaka-street.jp/topics/1807'],
 'ichikawa': ['https://www.tekona.net/bunkakaikan/event/19508/'],
 'maseki': ['https://maseki.co.jp/live/nakatsugawa_mgc'],
}
def one(k):
    r = []
    for i, u in enumerate(S[k]):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read()
            m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
            t = b.decode(m.group(1).decode() if m else 'utf-8', 'replace')
            t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', t)
            t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
            t = '\n'.join(x.strip() for x in t.splitlines() if x.strip())
            io.open(O + '%s_%d.txt' % (k, i), 'w', encoding='utf-8').write(u + '\n' + t)
            r.append('##### %s\n%s' % (u, t[:2200]))
        except Exception as e:
            r.append('##### %s 読めない %r' % (u, e))
    return '\n'.join(r)
with ThreadPoolExecutor(6) as ex:
    for x in ex.map(one, S):
        print(x)
