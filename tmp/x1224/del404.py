# -*- coding: utf-8 -*-
# 12/24 朝 e+ のページが無くなった 7枠を外す＝どれも公演日がもう過ぎた回（11/3〜12/12）の売り切れの印の枠・カードには先の公演の枠が残る
#  （照合 reconcile_eplus の FETCH-404・tmp/x1223/day/rec_after_tour23.txt）→ logs/removed に直URL
import io, os, sys, time, datetime as dt
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
GONE = {
    40001: ['https://eplus.jp/sf/detail/2513350001-P0030148P021001', 'https://eplus.jp/sf/detail/2513350001-P0030149P021001',
            'https://eplus.jp/sf/detail/2513350001-P0030156P021001', 'https://eplus.jp/sf/detail/2513350001-P0030157P021001'],
    40703: ['https://eplus.jp/sf/detail/3408230001-P0030036P021001', 'https://eplus.jp/sf/detail/3408230001-P0030028P021001'],
    44639: ['https://eplus.jp/sf/detail/4162590001-P0030019P021001'],
}
today = dt.date(2026, 12, 24)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del404_24'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
rows = []
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    s, e, E = C.locate(t)
    for x in E:
        if x['id'] not in GONE:
            continue
        keep = []
        for tk in x['tickets']:
            if tk.get('url') in GONE[x['id']]:
                assert tk['date'] < today.isoformat(), tk  # 締切が過ぎた枠だけ
                rows.append('- id%d %s／%s 「%s」 %s' % (x['id'], x['artist'], x['name'], tk['type'], tk['url']))
            else:
                keep.append(tk)
        assert keep, x['id']
        x['tickets'] = keep
    assert len(rows) == 7, len(rows)
    t = t[:s] + C.dump(E, True, '\r\n') + t[e:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
finally:
    os.remove(LK)
with io.open('logs/removed_2026-12-24.md', 'a', encoding='utf-8') as f:
    f.write('\n## 12/24 朝 e+ のページが無くなった枠（公演日が過ぎた回・売り切れの印）を外した 7枠（カードは残る）\n' + '\n'.join(rows) + '\n')
print('外した', len(rows))
