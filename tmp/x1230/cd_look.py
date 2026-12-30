# 読むだけ：台帳で CD があった名前と、付ける先のカードを並べる
import io, json, os, re, sys, unicodedata, html
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
src = io.open('tmp/x1230/cd_fill.py', encoding='utf-8').read().split("mode = sys.argv[1]")[0]
exec(src)
J = json.load(io.open(LEDGER, encoding='utf-8'))
by = {}
for e in load():
    k = K(e.get('artist'))
    if k in J and J[k]['n'] >= 1 and lacks(e) and not SP.search(e['artist']): by.setdefault(k, []).append(e)
for k, L in by.items():
    print('■', J[k]['name'], '|', J[k]['ex'][:60])
    for e in L[:3]: print('   ', e['id'], e['genre'], e.get('date'), (e.get('event') or e.get('title') or '')[:60], '/', str(e.get('venue') or '')[:40])
    if len(L) > 3: print('    ほか', len(L) - 3)
print('名前', len(by), 'カード', sum(map(len, by.values())))
