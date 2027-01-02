# 鈴木雅之ほか「だれもいない」カードに、なぜ名前のページがないか（読むだけ）
import collections, io, json, os, sys
from datetime import date
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
E = B.A.extract_events_array('index.html'); m = json.load(io.open('js/ev_artists.json', encoding='utf-8'))['e']; T = date(2027, 1, 2)
c = collections.Counter(); ex = collections.defaultdict(list)
for e in E:
    if str(e['id']) in m: continue
    ns = B.artist_names(e)
    w = ('新着' if e.get('genre') == 'new' else '売り切れ・買える枠なし' if not B.ticket_rows(e, T) else '名前に分けられない（催し名など）' if not ns
         else '公演名と同じ・公式Xなし' if not B.cast_ok(e) else 'その他')
    c[w] += 1; ex[w].append((e['id'], (e.get('artist') or '')[:24]))
print(c)
for w, v in ex.items(): print(w, v[::max(1, len(v) // 12)][:12])
for e in E:
    if '鈴木雅之' in (e.get('artist') or ''): print(e['id'], e['genre'], e['artist'][:40], len(B.ticket_rows(e, T)), B.cast_ok(e), str(e['id']) in m, B.official_x('鈴木雅之'))
