import sys, os, re
D = os.path.dirname(os.path.abspath(__file__))
# 使い方: view2.py ファイル名 正規表現 前後の行数 ...（3つ組）
out = []
a = sys.argv[1:]
for k in range(0, len(a), 3):
    name, pat, ctx = a[k], a[k + 1], int(a[k + 2])
    s = [l.strip() for l in open(os.path.join(D, name), encoding='utf-8').read().split('\n') if l.strip()]
    out.append('##### ' + name)
    keep = set()
    for i, l in enumerate(s):
        if re.search(pat, l):
            for j in range(max(0, i - ctx), min(len(s), i + ctx + 1)):
                keep.add(j)
    for j in sorted(keep):
        out.append(re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '(メール略)', s[j])[:600])
open(os.path.join(D, 'view.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
