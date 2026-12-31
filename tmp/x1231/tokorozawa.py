# -*- coding: utf-8 -*-
# 所沢「爆生!!お笑い」1/17 15:00 の e+ の枠（P0030136P021002）を売り切れ表示に。
#  根拠＝12/31 夜に e+ の個別ページで「先着一般発売 予定枚数終了」「受付は全て終了しました」
#  python tokorozawa.py [--apply]
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
KEY = '0834340001-P0030136P021002'
L = 'tmp/x1112/index.lock'
apply = '--apply' in sys.argv
if apply:
    fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'tokorozawa'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s)
    n = 0
    for e in E:
        if '爆生' in json.dumps(e, ensure_ascii=False) and '所沢' in json.dumps(e, ensure_ascii=False):
            print(json.dumps(e, ensure_ascii=False, indent=1))
        for t in e['tickets']:
            if KEY in (t.get('url') or '') and not t.get('soldout'):
                t['soldout'] = True; t['soldoutSince'] = '2026-12-31'; n += 1
                print('印', e['id'], t['type'], t['date'])
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('印を付けた枠', n, 'check', C.check(s, out, E))
    if apply and n == 1:
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f:
            f.write(out)
        print('書いた')
finally:
    if apply:
        os.remove(L)
