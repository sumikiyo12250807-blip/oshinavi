# -*- coding: utf-8 -*-
# 12/7・12/8 の表紙づくりの下見：meta・行の数・名前・姐さんの絵の場所を1枚に書き出す
import io, os, json, glob
V = 'C:/Users/user/oshinavi/tmp/video/'
out = []
for d in ['matome1207b', 'matome1207x', 'matome1208o', 'matome1208p']:
    p = V + d + '/'
    out.append('==== ' + d)
    for fn in ['meta.txt', 'render1208.txt']:
        if os.path.exists(p + fn):
            out.append('-- ' + fn)
            out.append(io.open(p + fn, encoding='utf-8', errors='replace').read())
    for fn in sorted(glob.glob(p + 'rows*.json')):
        try:
            j = json.load(io.open(fn, encoding='utf-8'))
            rows = j if isinstance(j, list) else j.get('rows', j)
            out.append('-- %s 行=%d' % (os.path.basename(fn), len(rows)))
            for r in rows[:40]:
                out.append('   ' + json.dumps(r, ensure_ascii=False)[:160])
        except Exception as e:
            out.append('-- %s 読めない %s' % (fn, e))
    for sub in ['poses', 'pose', 'anesan', 'chars']:
        if os.path.isdir(p + sub):
            out.append('-- %s: %s' % (sub, ' '.join(sorted(os.listdir(p + sub)))))
    out.append('-- png: ' + ' '.join(sorted(os.path.basename(x) for x in glob.glob(p + '*.png'))))
    out.append('-- mp4: ' + ' '.join(sorted(os.path.basename(x) for x in glob.glob(p + '*.mp4'))))
io.open('C:/Users/user/oshinavi/tmp/x1204/vid/peek_thumb.txt', 'w', encoding='utf-8').write('\n'.join(out))
