# -*- coding: utf-8 -*-
# 12/4 抜き打ちの直し（売り場で確かめた分だけ）
#  47117 小林香里「春の室内楽 第2回」＝ぴあの出演の欄の共演2人（植村理葉・渡邉辰紀）
#  7996 Banksia Trio＝e+ の出演の欄のメンバー3人（須川崇志・林正樹・石若駿）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot1204'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    assert by[47117]['artist'] == '小林香里', by[47117]['artist']
    assert by[7996]['artist'] == 'Banksia Trio', by[7996]['artist']
    by[47117]['artist'] = '小林香里／植村理葉／渡邉辰紀'
    by[7996]['artist'] = 'Banksia Trio／須川崇志／林正樹／石若駿'
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('ok')
