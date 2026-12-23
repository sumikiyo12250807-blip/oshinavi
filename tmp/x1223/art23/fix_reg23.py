# -*- coding: utf-8 -*-
# 12/23 記事の FC で見つかった登録の食い違いを直す（鍵の中で index.html を書く）
#  42983 福山蒼井トークショー2027春：出演に夜の部のゲスト 江口拓也(夜の部のみ)を足す（e+ と音泉＝「ゲスト:逢坂良太(昼の部のみ)、江口拓也(夜の部のみ)」）
#   12/28 一般発売の締切の時刻（e+：昼の部 1/16 12:30・夜の部 1/16 15:30）を枠の表記に足す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_reg23'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    s, e, E = C.locate(t)
    x = [z for z in E if z['id'] == 42983]
    assert len(x) == 1
    x = x[0]
    assert x['artist'] == '福山潤／蒼井翔太／逢坂良太(昼の部のみ)', x['artist']
    x['artist'] = '福山潤／蒼井翔太／逢坂良太(昼の部のみ)／江口拓也(夜の部のみ)'
    n = 0
    for tk in x['tickets']:
        if tk['type'] == '先着一般発売（東京 R9年 1/16 14:00公演）12/28 10:00発売':
            tk['type'] += '〜R9年 1/16 12:30'; n += 1
        elif tk['type'] == '先着一般発売（東京 R9年 1/16 17:00公演）12/28 10:00発売':
            tk['type'] += '〜R9年 1/16 15:30'; n += 1
    assert n == 2, n
    t = t[:s] + C.dump(E, True, '\r\n') + t[e:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
    print('ok', x['artist'], [tk['type'] for tk in x['tickets']])
finally:
    os.remove(LK)
