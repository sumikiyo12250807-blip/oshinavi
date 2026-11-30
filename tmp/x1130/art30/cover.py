# -*- coding: utf-8 -*-
# 取りこぼし（登録→本文）：3組の まだ買える／これから売る 枠を全部出し、公演日（M/D）が本文に出ているかを見る
import io, sys, re, json
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
D = 'C:/Users/user/oshinavi/tmp/x1130/art30/'
KEYS = {'shimazuaya': r'島津亜矢', 'hanzakiyoshiko': r'半[崎﨑]美子', 'takechiyo': r'竹千代真打'}
out = io.open(D + 'cover.txt', 'w', encoding='utf-8')
for k, pat in KEYS.items():
    body = io.open(D + k + '.md', encoding='utf-8').read()
    out.write('##### %s\n' % k)
    for e in E:
        if not re.search(pat, (e.get('name') or '') + ' ' + (e.get('artist') or '')):
            continue
        for t in e.get('tickets') or []:
            if (t.get('date') or '') < '2026-11-30':
                continue
            ty = t.get('type') or ''
            m = re.search(r'(\d+/\d+)(?:[〜～](\d+/\d+))?公演', ty)
            show = m.group(1) if m else '?'
            hit = ('%s(' % show) in body or (' %s' % show) in body or ('%s' % show) in body
            out.write('%s %s id%s ｜%s｜ 本文に公演日 %s\n' % ('✅' if hit else '❌', '売切' if t.get('soldout') else '  ', e['id'], ty[:70], show))
out.close()
print('ok')
