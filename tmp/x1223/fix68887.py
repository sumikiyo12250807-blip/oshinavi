# -*- coding: utf-8 -*-
# 68887 センダイガールズ京都：ヒールの足し算で古い「12/23 12:00発売」の枠が残った＝ぴあの買える枠は1つ（reconcile STALE）→ 古い枠を外す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix68887'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    s, e, E = C.locate(t)
    x = [z for z in E if z['id'] == 68887]
    assert len(x) == 1
    x = x[0]
    before = len(x['tickets'])
    x['tickets'] = [k for k in x['tickets'] if k.get('type') != '一般発売（京都 R9年 2/12公演）12/23 12:00発売']
    assert before == 2 and len(x['tickets']) == 1, x['tickets']
    t = t[:s] + C.dump(E, True, '\r\n') + t[e:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
    print('ok', x['tickets'])
finally:
    os.remove(LK)
