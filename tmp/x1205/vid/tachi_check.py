# -*- coding: utf-8 -*-
# 歌詞の「たち」と、カードの出演者の欄（／で2人以上）が一致するかを 12/8・12/9 の歌詞の行で確かめる
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())}
o = io.open('C:/Users/user/oshinavi/tmp/x1205/vid/tachi_check.txt', 'w', encoding='utf-8')
for f in ('C:/Users/user/oshinavi/tmp/x1205/vid/lyrics1209.py', 'C:/Users/user/oshinavi/tmp/x1204/vid/lyrics1208.py'):
    try:
        s = io.open(f, encoding='utf-8').read()
    except IOError:
        o.write('無い %s\n' % f); continue
    for m in re.finditer(r"\('(\d\d:\d\d)', (\d+), '@@(.+?)@@( たち)?'", s):
        i = int(m.group(2)); e = E.get(i)
        if not e:
            o.write('%s id%s カード無し\n' % (f[-16:], i)); continue
        names = [x for x in (e.get('artist') or '').split('／') if x.strip()]
        multi = len(names) > 1
        o.write('%s %s id%d %s 歌詞たち=%s 出演%d人 %s ｜%s\n' % (f[-16:], '✅' if multi == bool(m.group(4)) else '❌', i, m.group(3), bool(m.group(4)), len(names), (e.get('artist') or '')[:50], e.get('name', '')[:30]))
o.close()
