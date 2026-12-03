import sys, os
# ナタリーのニュース本文だけ（タイトル行〜「この記事の画像」or「関連記事」2個目まで）を抜く
D = os.path.dirname(os.path.abspath(__file__))
out = []
for f in sys.argv[1:]:
    L = open(os.path.join(D, f), encoding='utf-8').read().split('\n')
    s = 0
    for k, l in enumerate(L):
        if 'シェア / いいねされた数' in l:
            s = k; break
    e = len(L)
    for k in range(s, len(L)):
        if 'この記事の画像' in L[k] or 'ページの先頭へ' in L[k] or 'Google検索でナタリー' in L[k]:
            e = k; break
    out.append('===== ' + f + '\n' + L[2] + '\n' + '\n'.join(L[s:e]))
open(os.path.join(D, 'ext_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
