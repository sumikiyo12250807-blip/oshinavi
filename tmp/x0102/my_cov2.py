# ボタンのないカードのうち、出演者の中に「もう名前のページがある人」がいる枚数（読むだけ）
import collections, io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, build_artist_pages as B, x_artist_link as L
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); m = json.load(io.open('js/ev_artists.json', encoding='utf-8'))
reg = json.load(io.open('tools/artist_pages.json', encoding='utf-8')); live = L.live()
no = [e for e in E if not m['e'].get(str(e['id']))]
hit, rest, big = [], [], 0
for e in no:
    ps = [p.strip() for p in re.split(r'[／/、,]', re.sub(r'[（(][^（）()]*[)）]', '', e.get('artist') or '')) if p.strip()]
    big += len(ps) > 6
    g = [p for p in ps if len(p) >= 2 and str(reg.get(B.norm(p), '')) and os.path.exists('artist/%s.html' % reg.get(B.norm(p)))]
    (hit if g else rest).append((e, g))
print('ボタンなし', len(no), '7人以上', big, 'ページのある人がいる', len(hit), 'だれもいない', len(rest))
print('いまある人', collections.Counter(e['genre'] for e, g in hit).most_common(8)); print('いない', collections.Counter(e['genre'] for e, g in rest).most_common(12))
for e, g in hit[::max(1, len(hit) // 15)]: print('  ', e['id'], e['genre'], e['name'][:30], '→', g[:4], len(g))
print('---')
for e, g in rest[::max(1, len(rest) // 15)]: print('  ', e['id'], e['genre'], e['name'][:40], '|', (e.get('artist') or '')[:40])
