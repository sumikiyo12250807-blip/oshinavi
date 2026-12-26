# -*- coding: utf-8 -*-
# 抜き打ちの直しに足りない売り場ページ（FANY・e+）を読む（読むだけ・同じ売り場は3秒おき・売り場ごとに同時）
import html, io, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
O = 'C:/Users/user/oshinavi/tmp/x1226/ochan/ven/'
E = 'https://eplus.jp/sf/detail/'
S = {
 'fany': ['https://ticket.fany.lol/reception/76467/60739', 'https://ticket.fany.lol/reception/76468/60740'],
 'eplus': [E + x for x in ('4447350001', '1426670001-P0030022P021001', '1426670001-P0030024P021001', '1426670001-P0030025P021001',
           '1426670001-P0030028P021001', '1426670001-P0030029P021001', '0146610001-P0030891P021001',
           '3603670001-P0030009P021001', '3603670001-P0030010P021004', '3603670001-P0030010P021003')],
}
def one(k):
    r = []
    for i, u in enumerate(S[k]):
        if i: time.sleep(3)
        n = u.split('/')[-1]
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read().decode('utf-8', 'replace')
            t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', b)
            t = '\n'.join(x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', t)).splitlines() if x.strip())
            io.open(O + 'b_%s_%s.txt' % (k, n), 'w', encoding='utf-8').write(u + '\n' + t)
            io.open(O + 'b_%s_%s.html' % (k, n), 'w', encoding='utf-8').write(b)
            L = t.splitlines()
            if k == 'fany':
                a = next((j for j, x in enumerate(L) if x == '公演'), 0); r.append('##### %s\n%s' % (u, ' | '.join(L[a:a + 14])))
            elif '-' not in n:
                r.append('##### %s\n%s\n%s' % (u, '\n'.join(sorted(set(re.findall(r'4447350001-P\d+P\d+', b)))), ' | '.join(x for x in L if re.search(r'2027/|開演|受付中|枚数終了|の陣', x))[:2500]))
            else:
                a = next((j for j, x in enumerate(L) if 'チケット情報ページです' in x), 0)
                b2 = next((j for j, x in enumerate(L) if '受付は全て終了' in x), a + 60)
                r.append('##### %s\n%s' % (u, ' | '.join([L[a][:110]] + L[max(a + 1, b2 - 45):b2])))
        except Exception as e:
            r.append('##### %s 読めない %r' % (u, e))
    return '\n'.join(r)
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(one, S): print(x)
