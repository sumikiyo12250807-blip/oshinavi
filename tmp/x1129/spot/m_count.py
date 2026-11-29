# -*- coding: utf-8 -*-
# gate_fields M（出演者が公演名のまま）に「フェス・ショウ・ショー」と「公演名から末尾の括弧を外すと同じ」を足すと何件増えるか
import io, re, sys, collections
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
import gate_fields as GF
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
ok = GF._artist_ok()
NEW = re.compile(r'フェス|ショウ|ショー|FES|Fes')
def strip_tail(x):
    return re.sub(r'\s*[（(][^（()）]{1,6}[)）]\s*$', '', (x or '').strip())
old, add = [], []
for e in E:
    if e.get('genre') == 'new':
        continue
    o = GF.artist_looks_like_title(e, ok)
    if o:
        old.append(e['id']); continue
    a = (e.get('artist') or '').strip()
    if not a or '／' in a or a in ok:
        continue
    nm = (e.get('name') or '').strip()
    hit = ''
    if a != nm and strip_tail(nm) == a:
        hit = '括弧'
    elif NEW.search(a) and a == nm:
        hit = '言葉（名前＝公演名）'
    elif NEW.search(a):
        hit = '言葉（名前≠公演名）'
    if hit:
        add.append((hit, e['id'], a[:40], nm[:40]))
out = io.open('C:/Users/user/oshinavi/tmp/x1129/spot/m_count.txt', 'w', encoding='utf-8')
out.write('今の M（振り分け済み）%d\n足すと増える %d\n%s\n\n' % (len(old), len(add), dict(collections.Counter(h for h, *_ in add))))
for x in add:
    out.write('%s\t%s\t%s\t%s\n' % x)
out.close()
print(len(old), len(add))
