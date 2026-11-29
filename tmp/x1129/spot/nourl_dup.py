# -*- coding: utf-8 -*-
# 3件の「飛び先の無い枠」が、同じ名前・同じ締切の飛び先のある枠と二重になっているかを見る
import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1129/spot/nourl_dup.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] not in (3303, 4625, 4845):
        continue
    tk = e.get('tickets') or []
    withu = {(t.get('type'), t.get('date')) for t in tk if t.get('url')}
    out.write('== %s %s links.pia=%s\n' % (e['id'], e.get('name'), (e.get('links') or {}).get('pia')))
    for t in tk:
        tag = '' if t.get('url') else ('二重' if (t.get('type'), t.get('date')) in withu else '★飛び先なし・相方なし')
        out.write('  %s ｜ %s ｜ %s ｜ %s%s\n' % (tag, t.get('type'), t.get('date'), t.get('url') or '', ' 売切' if t.get('soldout') else ''))
out.close()
