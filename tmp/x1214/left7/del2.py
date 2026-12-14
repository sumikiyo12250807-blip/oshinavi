# -*- coding: utf-8 -*-
# 12/14 昼：61324 上原理生（ぴあ 2645904 が消えた・同じ公演は 61787＝2646342 で載っている）・66543 マーチング祭（ぴあ 2691688 が消えた・どの売り場にも観覧券なし）
#  係2人（left7/result.md・del_check.md＝「消すのは誤り」の前提）がどちらも「外す」で割れなかった → 控えを取って外し、logs/removed に直URL
import io, os, shutil, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del2'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
rows = []
try:
    shutil.copyfile('index.html', 'index.html.bak_1214_del61324_66543')
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    WHY = {61324: 'ぴあのページ（2645904）が「公演情報が見つかりませんでした」。同じ日・同じ会場の同じ公演はぴあ 2646342 で売っていて 61787 に載っている＝二重',
           66543: 'ぴあのページ（2691688）が「公演情報が見つかりませんでした」。ぴあ・e+・楽天で0件、主催の公式にも観覧券の売り場と発売日の案内なし＝売り場が出たら載せ直す'}
    keep = []
    for e in E:
        if e['id'] in WHY:
            urls = sorted({u for u in [e.get('links', {}).get('pia')] + [t.get('url') for t in e['tickets']] if u})
            rows.append('- %d %s（%s・%s）｜%s\n%s' % (e['id'], e['name'], e.get('venue', ''), e.get('date', ''), WHY[e['id']],
                                                    '\n'.join('  ' + u for u in urls)))
        else:
            keep.append(e)
    assert len(E) - len(keep) == 2
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(keep, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
L = 'logs/removed_2026-12-14.md'
io.open(L, 'a', encoding='utf-8').write('\n## 12/14 昼 ぴあのページが消えた2件（係2人の確かめ・tmp/x1214/left7/result.md・del_check.md）\n' + '\n'.join(rows) + '\n')
print('\n'.join(rows))
