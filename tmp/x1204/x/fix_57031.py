# -*- coding: utf-8 -*-
# 12/4 X 準備の独立FC：id57031 の名前を主催（サントリーホール）の公式の公演名に
#   https://www.suntory.co.jp/suntoryhall/schedule/detail/20270110_M_2.html「サントリーホール40周年記念 五嶋みどり『コンチェルト・マチネ』」1/10 14時開演
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix57031'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 57031][0]
    assert e['name'] == 'サントリーホール開館40周年記念 五嶋みどり『協奏曲の夕べ』', e['name']
    e['name'] = 'サントリーホール40周年記念 五嶋みどり『コンチェルト・マチネ』'
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('ok')
