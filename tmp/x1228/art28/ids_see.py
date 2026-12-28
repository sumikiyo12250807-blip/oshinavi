# 読むだけ：記事が見るカードがあるか・いまの枠
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read(); a, b, E = C.locate(s); D = {e['id']: e for e in E}
for i in (36750, 45970, 42970, 34292, 34293, 57592, 57593, 65927, 66640, 73147, 73601, 72918, 73080, 73051):
    e = D.get(i)
    if not e: print('🚨 ない', i); continue
    print('■', i, e['name'][:50], '|', e.get('date'), '| 枠', len(e['tickets']))
    for t in e['tickets'][:60 if i == 36750 else 8]: print('    ', t['type'], '売切' if t.get('soldout') else '')
