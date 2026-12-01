# -*- coding: utf-8 -*-
# 中止・延期の見回り（すちこ 12/1夜「中止は今までもあったはず　他に中止がないか見回って」）
#   ① 売り場ごとの見直しの記録（logs/*.md・tmp の番人/heal/reconcile の報告）に「中止」「延期」が出た id
#   ② 今の登録のカードの名前・枠の受付名・出演者に「中止」「延期」
#   → 今も載っているものだけ、枠と売り場の URL を並べる（見るだけ）
import io, re, glob, os, sys, json
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
R = 'C:/Users/user/oshinavi/'
E = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
WORD = re.compile(r'中止|延期|開催見合わせ|公演取りやめ|取り止め|取りやめ')
hits = {}
files = glob.glob(R + 'logs/*.md') + glob.glob(R + 'tmp/*report*.txt') + glob.glob(R + 'tmp/x11*/**/*rec*.txt', recursive=True) \
    + glob.glob(R + 'tmp/x12*/**/*rec*.txt', recursive=True) + glob.glob(R + 'tmp/x11*/**/*gate*.txt', recursive=True) + glob.glob(R + 'tmp/x12*/**/*gate*.txt', recursive=True)
for p in files:
    if 'removed_' in p:
        continue
    try:
        t = io.open(p, encoding='utf-8', errors='replace').read()
    except Exception:
        continue
    for l in t.splitlines():
        if not WORD.search(l):
            continue
        for m in re.finditer(r'id\s*=?\s*(\d{2,6})', l):
            i = int(m.group(1))
            hits.setdefault(i, set()).add((os.path.basename(p), l.strip()[:160]))
for i, e in E.items():
    blob = ' '.join([e.get('name') or '', e.get('artist') or ''] + [t.get('type') or '' for t in e.get('tickets') or []])
    if WORD.search(blob):
        hits.setdefault(i, set()).add(('カードの字', WORD.search(blob).group(0) + '｜' + blob[:140]))
out = io.open(R + 'tmp/x1201/cancel_scan2.txt', 'w', encoding='utf-8')
live = sorted(i for i in hits if i in E)
out.write('記録・カードに中止/延期の字 %d件・今も載っている %d件\n' % (len(hits), len(live)))
for i in live:
    e = E[i]
    out.write('##### id%d %s｜%s｜%s｜genre=%s\n' % (i, e.get('name'), e.get('dateLabel'), e.get('venue'), e.get('genre')))
    out.write('   links %s\n' % json.dumps({k: v for k, v in (e.get('links') or {}).items() if v and k != 'amazon'}, ensure_ascii=False)[:300])
    for src, l in sorted(hits[i])[-4:]:
        out.write('   記録 %s ｜ %s\n' % (src, l))
    for t in e.get('tickets') or []:
        out.write('     枠 %s | %s~%s | %s%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url'), ' 売切' if t.get('soldout') else ''))
out.close()
print(len(hits), len(live))
