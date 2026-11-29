# -*- coding: utf-8 -*-
# 11/29 抜き打ちの続き（鍵の中）：
#  ① tools/artist_ok.txt に「オカモトショウ」（人の名前・番人 M の「ショウ」で読み違えた）
#  ② 44790 出演者「アルカラ/ABSTRACT MASH 俺たちのヴァイブレイトショウ」（公演名のまま）→ e+ の出演どおり「アルカラ／ABSTRACT MASH」
#  ③ 42983 出演者「福山潤、蒼井翔太／…」→「福山潤／蒼井翔太／逢坂良太(昼の部のみ)」
#  ④ 44790 と 44842（同じ題の2枚）の公演日・会場・飛び先を書き出す（同じ公演か見る）
import io, os, re, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1129/spot/fix_m2.txt', 'w', encoding='utf-8')
ok = io.open('tools/artist_ok.txt', encoding='utf-8').read()
if '\nオカモトショウ\n' not in ok + '\n':
    io.open('tools/artist_ok.txt', 'a', encoding='utf-8').write(('' if ok.endswith('\n') else '\n') + 'オカモトショウ\n')
out.write('① artist_ok にオカモトショウ\n')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_m2'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    for i, x, y in ((44790, '"artist":"アルカラ/ABSTRACT MASH 俺たちのヴァイブレイトショウ"', '"artist":"アルカラ／ABSTRACT MASH"'),
                    (42983, '"artist":"福山潤、蒼井翔太／逢坂良太(昼の部のみ)"', '"artist":"福山潤／蒼井翔太／逢坂良太(昼の部のみ)"')):
        a = s.index('"id":%d,' % i); b = s.index('"id":', a + 5)
        seg = s[a:b]
        assert seg.count(x) == 1, (i, x)
        s = s[:a] + seg.replace(x, y) + s[b:]
        out.write('id%d 直した\n' % i)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
finally:
    os.remove(LK)
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for e in E:
    if e['id'] in (44790, 44842):
        out.write(json.dumps({k: e.get(k) for k in ('id', 'genre', 'name', 'artist', 'date', 'dateLabel', 'venue', 'links', 'tickets')}, ensure_ascii=False) + '\n')
out.close()
print('ok')
