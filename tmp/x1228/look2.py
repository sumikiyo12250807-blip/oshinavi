# -*- coding: utf-8 -*-
# イープラス・ぴあの残りのページを読む（売り場は別々なので2本並べる・読むだけ）
import html, io, os, re, subprocess, sys, time, threading
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1228/pages/'
E = 'https://eplus.jp/sf/detail/'; P = 'https://t.pia.jp/pia/event/event.do?'
A = [('e_ag12', E + '3545230001-P0030012P021001'), ('e_ag13', E + '3545230001-P0030013P021001'),
     ('e_tg21', E + '4567770001-P0030002P021001'), ('e_tg22', E + '4567770001-P0030002P021002'), ('e_tg41', E + '4567770001-P0030004P021001')]
B = [('p_51842', P + 'eventBundleCd=b2672019'), ('p_53766', P + 'eventBundleCd=b2672225'), ('p_57000', P + 'eventBundleCd=b2672436'), ('p_58961', P + 'eventBundleCd=b2672474')]
out = {}
def go(L):
    for n, u in L:
        f = D + n + '.html'
        if not os.path.exists(f):
            subprocess.run(['curl', '-sL', '-m', '40', '-A', 'Mozilla/5.0', '-o', f, u]); time.sleep(4)
        t = io.open(f, encoding='utf-8', errors='replace').read()
        t = re.sub(r'(?s)<(script|style|noscript)[^>]*>.*?</\1>', ' ', t)
        t = [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', t)).splitlines() if x.strip()]
        if n[0] == 'e':
            i = next((k for k, x in enumerate(t) if '絞り込んで' in x), 0); j = next((k for k, x in enumerate(t) if '受付は全て終了' in x), i + 60)
        else:
            i = next((k for k, x in enumerate(t) if x == '公演期間'), 0); j = next((k for k, x in enumerate(t) if x == 'アイコン説明'), i + 60)
        out[n] = '\n## %s %s\n%s' % (n, u, ' / '.join(t[i + 1:j]))
T = [threading.Thread(target=go, args=(x,)) for x in (A, B)]
[x.start() for x in T]; [x.join() for x in T]
for n, _ in A + B: print(out.get(n, n + ' 読めない'))
