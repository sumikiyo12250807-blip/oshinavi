# -*- coding: utf-8 -*-
# 飛び先の無い枠が、同じカードの飛び先のある枠と「名前・締切・発売日・売り切れの印」まで同じ＝二重 → 飛び先の無い方を外す（鍵の中）
#   11/29 37764 の型の点検で 3303・4625・4845 に見つかった。外すのは中身が同じ写しだけ（買える受付は1つも減らない）
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
apply = '--apply' in sys.argv
out = io.open('tmp/x1129/spot/dedup_nourl.txt', 'w', encoding='utf-8')
if apply:
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'dedup_nourl'); os.close(fd); break
        except FileExistsError:
            time.sleep(15)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(s)
    k = lambda t: (t.get('type'), t.get('date'), t.get('startDate'), bool(t.get('soldout')))
    n_e = n_t = 0
    for e in E:
        tk = e.get('tickets') or []
        withu = {k(t) for t in tk if t.get('url')}
        keep = [t for t in tk if t.get('url') or k(t) not in withu]
        if len(keep) < len(tk):
            n_e += 1; n_t += len(tk) - len(keep)
            out.write('id%s %s ｜ 外す %d枠（%s）\n' % (e['id'], (e.get('name') or '')[:40], len(tk) - len(keep),
                      ' / '.join(t.get('type') for t in tk if t not in keep)[:200]))
            if apply:
                e['tickets'] = keep
    out.write('カード %d・枠 %d%s\n' % (n_e, n_t, ' → 書いた' if apply else '（下見）'))
    if apply and n_t:
        st, en, _ = C.locate(s)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(s[:st] + C.dump(E, True, '\r\n') + s[en:])
finally:
    if apply:
        os.remove(LK)
out.close()
print(n_e, n_t)
