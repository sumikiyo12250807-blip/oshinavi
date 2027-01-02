# 「公演名＝名前」だけで売り場の出演者の欄と照らし合わせていない組を書き出す（読むだけ＋表）
import collections, io, json, os, sys
from datetime import date
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
T = date(2027, 1, 2); by = collections.defaultdict(list); nm = {}
for e in B.A.extract_events_array('index.html'):
    if e.get('verified') is not True or e.get('genre') == 'new' or not B.ticket_rows(e, T) or not B.cast_ok(e): continue
    for n in B.artist_names(e):
        if not B.title_like_name(n, e): by[B.norm(n)].append(e); nm.setdefault(B.norm(n), n)
R = [(nm[k], v) for k, v in by.items() if B.only_title_source(nm[k], v)]
cc = json.load(io.open('tools/artist_castcheck.json', encoding='utf-8'))
def host(e):
    return [k for k, u in (e.get('links') or {}).items() if u and k != 'amazon']
print('組', len(R), 'カード', sum(len(v) for _, v in R), '｜照らし合わせ済みだが名前が無い', sum(any(str(e['id']) in cc for e in v) for _, v in R))
print(collections.Counter(h for _, v in R for h in (host(v[0]) or ['ほか'])), collections.Counter(v[0]['genre'] for _, v in R))
os.makedirs('tmp/x0102/ox', exist_ok=True)
with io.open('tmp/x0102/ox/names_C.txt', 'w', encoding='utf-8') as f:
    for n, v in R: f.write('%s\t%s\t%s\tid%s\n' % (n, v[0]['genre'], v[0]['name'], v[0]['id']))
io.open('tmp/x0102/cast_ids.txt', 'w', encoding='utf-8').write(','.join(str(e['id']) for _, v in R for e in v))
print(' / '.join(n for n, _ in R))
