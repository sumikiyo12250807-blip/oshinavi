import sys, re, os
D = os.path.dirname(os.path.abspath(__file__))
out = []
for name in sys.argv[1:]:
    p = os.path.join(D, name)
    L = open(p, encoding='utf-8').read().split('\n')
    out.append('===== ' + name)
    try:
        i = L.index('出演')
    except ValueError:
        i = 0
    out += L[i:i + 3]
    for k, l in enumerate(L):
        if '注意事項' in l and k > i:
            out += L[k:k + 4]
            break
    for k, l in enumerate(L):
        if l.strip() == '公演' and k > i:
            end = k
            while end < len(L) and 'FANY関連サービス' not in L[end]:
                end += 1
            out += L[k:end]
            break
open(os.path.join(D, 'ext_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
