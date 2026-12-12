# -*- coding: utf-8 -*-
# 40699 原田真二 成城 R9年 1/23 の e+ 枠の名前を売り場どおり「先着一般発売」に直す
# 売り場 https://eplus.jp/sf/detail/0028620001-P0030076P021001 ＝「先着 一般発売 受付期間:2026/11/14(土)11:00～2027/1/21(木)18:00 受付中」
# （抽選プレオーダーは 10/24〜11/3 で受付終了）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix40699'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, ev = C.locate(s)
    n = 0
    for e in ev:
        if e.get('id') == 40699:
            for t in e['tickets']:
                if t.get('type') == '抽選プレオーダー受付（東京 R9年 1/23公演）〜1/21 18:00':
                    t['type'] = '先着一般発売（東京 R9年 1/23公演）〜1/21 18:00'
                    n += 1
    if n == 1:
        s2 = s[:a] + C.dump(ev, C.is_compact(s)) + s[b:]
        io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
    print('changed', n)
finally:
    os.remove(LK)
