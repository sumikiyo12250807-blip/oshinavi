# -*- coding: utf-8 -*-
# 37764 在日ファンクの型を手元で数える（売り場は叩かない）：
#   これからの枠に飛び先が無い × 同じカードのほかの枠は links.pia と違うぴあの公演ページを指す
#   ＝飛び先の無い枠はヒールが links.pia のページだけで探す → 別のページにある公演なら締切が入らない・売り切れも拾えない
import io, re, sys, collections
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
T = '2026-11-29'
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
rows = []
for e in E:
    if e.get('genre') == 'new' or (e.get('date') or '') < T:
        continue
    lp = (e.get('links') or {}).get('pia') or ''
    if 'eventCd=' not in lp:
        continue
    tk = e.get('tickets') or []
    nourl = [t for t in tk if not t.get('url') and (t.get('date') or '') >= T and not t.get('soldout')]
    other = {t['url'] for t in tk if t.get('url') and 't.pia.jp' in t['url'] and t['url'] != lp}
    if nourl and other:
        rows.append((e['id'], e.get('name') or '', len(nourl), len(other), nourl[0].get('type')))
out = io.open('C:/Users/user/oshinavi/tmp/x1129/spot/nourl_scan.txt', 'w', encoding='utf-8')
out.write('型の数 %d（飛び先の無いこれからの枠がある・ほかの枠は別のぴあのページ）\n' % len(rows))
for r in rows:
    out.write('%s\t%s\t飛び先なし%d・別ページ%d\t%s\n' % r)
out.close()
print(len(rows))
