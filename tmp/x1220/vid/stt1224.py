# -*- coding: utf-8 -*-
# 12/24 の見せ方に「絵を切り替える秒」を CFG から渡せるようにする（歌の話の行に合わせる）
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
for f, var in (('stage_window1224.py', 'STTw'), ('stage_book1224.py', 'STTb')):
    s = io.open(V + f, encoding='utf-8').read()
    old = "    log.write("
    assert s.count(old) == 1, f
    s = s.replace(old, "    if CFG.get('stt') and len(CFG['stt']) == len(%s):\n        %s = [float(x) for x in CFG['stt']]\n" % (var, var) + old, 1)
    io.open(V + f, 'w', encoding='utf-8').write(s)
m = io.open(V + 'mk_render1224.py', encoding='utf-8').read()
for k in ('o', 'p'):
    pass
m = m.replace("xwin=True, xwin_sfx=", "stt=%r, xwin=True, xwin_sfx=", 1)
m = m.replace("pbook=True,", "stt=%r, pbook=True,", 1)
m = m.replace("% (CAPS['owarai'], [tuple(x) for x in CH['o']], CAPS['jpop'], [tuple(x) for x in CH['p']])",
              "% (CH['stt_o'], CAPS['owarai'], [tuple(x) for x in CH['o']], CH['stt_p'], CAPS['jpop'], [tuple(x) for x in CH['p']])")
assert m.count('stt=%r') == 2 and "CH['stt_o']" in m
io.open(V + 'mk_render1224.py', 'w', encoding='utf-8').write(m)
print('ok')
