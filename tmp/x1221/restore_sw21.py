# -*- coding: utf-8 -*-
# 12/21 夕：ぴあの見直しの heal で枠が消えた2件（9126 浮世絵木版画 BSB 1→0・36105 ASKA 6→5）だけ HEAD の枠に戻す
#  ぴあのページの読みがおかしい（発売前 2019/10/19・when='' の解析不能）＝取り直しを信じない。ほかの heal はそのまま
import io, os, sys, json, subprocess, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
IDS = {9126, 36105}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'restore_sw21'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8')
    _, _, HE = C.locate(h)
    hb = {e['id']: e for e in HE if e['id'] in IDS}
    text = io.open('index.html', encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in text[:5000] else '\n'
    s, end, E = C.locate(text)
    n = 0
    for e in E:
        if e['id'] in IDS:
            print(e['id'], len(e.get('tickets') or []), '->', len(hb[e['id']]['tickets']))
            e['tickets'] = hb[e['id']]['tickets']
            for k in ('date', 'startDate'):
                if k in hb[e['id']]:
                    e[k] = hb[e['id']][k]
            n += 1
    assert n == 2
    text = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('ok')
