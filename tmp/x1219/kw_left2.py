# -*- coding: utf-8 -*-
# 52382 神楽SCOPE・61860 亀井聖矢：ぴあを名前で引いて、新しいページを探す（見るだけ）
import sys, time
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import pia_kw_search as K
for kw in ('神楽SCOPE', '亀井聖矢'):
    r = K.search(kw)
    print('=====', kw, len(r) if r else 0)
    for u, x in list((r or {}).items())[:40]:
        print('  ', x.get('title'), '|', x.get('status'), '|', x.get('rlsdate'), '|', x.get('perfdate'), '|', x.get('venue'), '|', u)
    time.sleep(3)
