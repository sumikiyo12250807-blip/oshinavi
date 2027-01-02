# マイ推しのボタンが出ないカードを数える（読むだけ）＝ev_artists.json に番号がないカード
import collections, io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, build_artist_pages as B
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); m = json.load(io.open('js/ev_artists.json', encoding='utf-8'))
no = [e for e in E if not m['e'].get(str(e['id']))]
print('全部', len(E), 'ボタンなし', len(no), '％', round(100 * len(no) / len(E), 1))
def why(e):
    a = (e.get('artist') or '').strip(); n = (e.get('name') or '').strip()
    live = any(not t.get('soldout') and not t.get('saleEnded') for t in e.get('tickets') or [])
    if not live: return '売り切れ・買える枠なし'
    if not a: return '出演者が空'
    if a == n: return '出演者の欄＝催しの名前'
    if B.SKIP_NAME.search(a): return '名前として使わない言葉が入っている'
    return 'その他'
c = collections.defaultdict(list)
for e in no: c[why(e)].append(e)
for k, v in sorted(c.items(), key=lambda x: -len(x[1])):
    print('\n##', k, len(v), collections.Counter(e.get('genre') for e in v).most_common(6))
    for e in v[::max(1, len(v) // 10)][:10]: print('  ', e['id'], e.get('genre'), '|', (e.get('artist') or '')[:45], '|', (e.get('name') or '')[:45])
for i in (73425, 75098, 74842, 68431, 72566): print(i, m['e'].get(str(i)), [m['n'].get(str(x)) for x in m['e'].get(str(i), [])])
