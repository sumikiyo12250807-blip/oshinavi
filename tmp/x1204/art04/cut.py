import sys, os
D = r'C:\Users\user\oshinavi\tmp\x1204\art04'
names = sys.argv[1:]
out = []
for n in names:
    L = open(os.path.join(D, n), encoding='utf-8').read().split('\n')
    # 「チケット一覧」から「スマチケとは」の手前まで
    try:
        a = next(i for i, x in enumerate(L) if '公演日や地域を指定' in x)
    except StopIteration:
        a = 0
    b = next((i for i, x in enumerate(L) if '受付は全て終了しました' in x or '関連のチケット情報' in x), len(L))
    out.append('===== ' + n)
    out += [x for x in L[a:b + 1]]
open(os.path.join(D, 'cut_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
