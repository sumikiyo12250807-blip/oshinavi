# -*- coding: utf-8 -*-
# 12/6 記事の候補：12/7〜12/10 に発売が始まる枠を持つ振り分け済みカード → 最後の締切が 12/21 以降（長く買える）
# → 前に書いた記事の組（台帳＋下書き）を外す → フォロワー（11/18 の調べ）の多い順（tmp/x1202/art02/cands.py の写し）
import io, json, sys, re, glob, os
sys.stdout.reconfigure(encoding='utf-8')
root = 'C:/Users/user/oshinavi/'
sys.path.insert(0, root + 'tools')
import compact_events as C
E = C.load(io.open(root + 'index.html', encoding='utf-8', newline='').read())
arts = json.load(io.open(root + 'tools/pickup_articles.json', encoding='utf-8'))['articles']
done_names = [a.get('name') or '' for a in arts]
done_ids = set()
for a in arts:
    done_ids.update(a.get('watch') or [])
for f in glob.glob(root + 'tmp/x1[12]*/art*/*.md') + glob.glob(root + 'tmp/x0*/art*/*.md'):
    b = os.path.basename(f)
    if b.endswith('_material.md') or b in ('brief.md', 'fc.md', 'fc2.md', 'fc_brief.md', 'fc2_brief.md', 'sources.md'):
        continue
    first = io.open(f, encoding='utf-8').read().strip().splitlines()[:1]
    if first:
        done_names.append(re.sub(r'^#+\s*', '', first[0]).strip())
done_ids.update([2168, 26881, 30564, 33586, 56980, 57058, 47130, 47056, 44187, 41821, 52361])
done_names += ['猿若祭', 'サカナクション', '辛島美登里', '永井真理子', 'ジョーカー・ゲーム', 'JOKER GAME', 'KEBABS', 'SHAKALABBITS', 'イキヅライブ', 'いきづらい部', '春畑道哉', '爆生', 'フラワーカンパニーズ', 'LISANI', 'リスアニ', '有村竜太朗', 'The London Way', 'ハンバート', 'M-1グランプリ', '榊原郁恵', '小林旭', '西山宏太朗', 'GRAND PRINCESS', '東京女子プロレス', 'あやめ十八番', 'FEST VAINQUEUR', '麻倉もも', 'ドンデコルテ', '四月は君の嘘', 'なんばグランド花月', 'Music Lane', '島根スサノオマジック', 'This is LAST', '島津亜矢', '半﨑美子', '半崎美子', '竹千代', '天童よしみ', '中村佳穂', '山里亮太', 'しずる', '木村家', '鳥羽一郎', 'ソッリマ']
fol = {}
for f in ('followers_A.json', 'followers_B.json'):
    for r in json.load(io.open(root + 'tmp/x1118/x/' + f, encoding='utf-8')):
        if r.get('followers'):
            fol[r['name']] = r['followers']
def fnum(v):
    if isinstance(v, (int, float)):
        return v
    m = re.search(r'([\d.]+)\s*(万)?', str(v))
    if not m:
        return 0
    return float(m.group(1)) * (10000 if m.group(2) else 1)
rows = []
for e in E:
    if e.get('genre') == 'new' or e['id'] in done_ids:
        continue
    T = e.get('tickets') or []
    st = [t for t in T if '2027-01-03' <= (t.get('startDate') or '') <= '2027-01-15']
    if not st:
        continue
    last = max((t.get('date') or '') for t in st)
    if last < '2027-01-22':
        continue
    nm = e.get('artist') or e.get('name') or ''
    nn = e.get('name') or ''
    if any(d and len(d) > 1 and ((nm and (nm in d or d in nm)) or (d in nn)) for d in done_names):
        continue
    f = max([fnum(v) for k, v in fol.items() if nm and (nm in k or k in nm)] or [0])
    url = (T[0].get('url') or '') if T else ''
    rows.append((f, e['id'], nm[:40], nn[:50], e.get('date'), e.get('genre'), min(t.get('startDate') for t in st), last, len(T), url))
rows.sort(key=lambda r: (-r[0], r[6]))
out = io.open(root + 'tmp/x0102/art02/cands.txt', 'w', encoding='utf-8')
out.write('候補 %d 件（前に書いた %d 組＋下書きを外した）\n' % (len(rows), len(arts)))
for r in rows:
    if '本公演' in r[3] or 'ticketdive' in r[9] or 'bleague' in r[9]:
        continue
    out.write('%s\t%s\t%s\t%s\t公演%s\t%s\t発売%s\t締切%s\t枠%s\t%s\n' % r)
print(len(rows))
