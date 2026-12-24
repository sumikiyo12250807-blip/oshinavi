# -*- coding: utf-8 -*-
# 描き直しの絵(xxxb.png)を正しい名前にし、元の絵は xxx_bad.png によける: python swap_img.py s03_q3 s11_q
import os, sys
D = 'C:/Users/user/Downloads/oden_owarai_1228_'
for k in sys.argv[1:]:
    new, cur, bad = D + k + 'b.png', D + k + '.png', D + k + '_bad.png'
    if not os.path.exists(new) or os.path.exists(bad):
        print(k, 'とばした（描き直しが無い／よけた絵がもうある）'); continue
    os.rename(cur, bad); os.rename(new, cur)
    print(k, '入れ替えた')
