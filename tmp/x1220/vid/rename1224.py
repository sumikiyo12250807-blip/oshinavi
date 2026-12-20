# -*- coding: utf-8 -*-
# 12/24 の見せ方の名前が古い部品（book・window）とぶつかる＝pbook・xwin に変える
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
for f, pairs in (('stage_book1224.py', [("CFG.get('book')", "CFG.get('pbook')"), ('def stage_book(', 'def stage_pbook('), ("CFG.get('book_caps')", "CFG.get('pbook_caps')"), ('book：', 'pbook：')]),
                 ('stage_window1224.py', [("CFG.get('window')", "CFG.get('xwin')"), ('def stage_window(', 'def stage_xwin('), ("CFG.get('window_sfx')", "CFG.get('xwin_sfx')"), ("CFG.get('window_caps')", "CFG.get('xwin_caps')"), ('window：', 'xwin：')]),
                 ('mk_render1224.py', [('window=True, window_sfx=', 'xwin=True, xwin_sfx='), ('window_caps=%r', 'xwin_caps=%r'), ('book=True,', 'pbook=True,'), ('book_caps=%r', 'pbook_caps=%r'),
                                       ("(stage_window if CFG.get('window') else stage_book if CFG.get('book') else", "(stage_xwin if CFG.get('xwin') else stage_pbook if CFG.get('pbook') else"),
                                       ("'stage_window' in s and 'stage_book' in s", "'stage_xwin' in s and 'stage_pbook' in s")])):
    s = io.open(V + f, encoding='utf-8').read()
    for o, n in pairs:
        assert s.count(o) >= 1, (f, o)
        s = s.replace(o, n)
    io.open(V + f, 'w', encoding='utf-8').write(s)
    print('ok', f)
