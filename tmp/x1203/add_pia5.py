# -*- coding: utf-8 -*-
# 名前で見つかった5公演の続き（peek_pia5.txt）
#  別の公演＝新しいカードで新着へ：2644603 落語教育委員会 R9 3/24 かめあり（45470 は 2/18 練馬）・2690392 東京グランド花月 R9 2/16〜2/21 IMM（43376〜80 は 1/1〜1/2 ステラボール）
#  同じ公演＝今のカードに ぴあの枠を足す（同じ URL の枠は足さない）：2629072 さだ工務店 東京 1/22 → 3477／2636449 東西狂言会 岡山 1/7 → 55133／2634740 Brand New Musical Concert → 30871
import io, os, sys, json, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
PY = sys.executable
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1203/'
o = io.open(D + 'add_pia5.txt', 'w', encoding='utf-8')
s = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(s)
nid = max(e['id'] for e in E) + 1
NEW = [('2644603', '三遊亭歌武蔵／柳家喬太郎／三遊亭兼好'), ('2690392', '東京グランド花月')]
ADD = [('2629072', 3477, 'さだまさし'), ('2636449', 55133, '野村萬斎'), ('2634740', 30871, '中川晃教')]
cand = []
for cd, art in NEW:
    cand.append({'newid': nid, 'artist': art, 'urls': ['https://ticket.pia.jp/pia/event.do?eventCd=' + cd]}); nid += 1
for cd, to, art in ADD:
    cand.append({'newid': 900000 + to, 'artist': art, 'urls': ['https://ticket.pia.jp/pia/event.do?eventCd=' + cd]})
json.dump(cand, io.open(D + 'add_pia5_cand.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([PY, 'tools/build_pia_entries.py', D + 'add_pia5_cand.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('build rc %d\n%s\n' % (r.returncode, r.stderr[-1500:]))
built = json.loads(r.stdout)
for b in built:
    o.write('作った id%s %s｜%s %s｜枠%d\n' % (b.get('id'), b.get('name'), b.get('venue'), b.get('date'), len(b.get('tickets', []))))
    for t in b.get('tickets', []):
        o.write('   %s %s %s\n' % (t.get('type'), t.get('date'), t.get('url')))
newb = [b for b in built if b.get('id', 0) < 900000 and b.get('tickets')]
addb = {b['id'] - 900000: b for b in built if b.get('id', 0) >= 900000 and b.get('tickets')}
json.dump(newb, io.open(D + 'add_pia5_new.json', 'w', encoding='utf-8'), ensure_ascii=False)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_pia5'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    if addb:
        s = io.open('index.html', encoding='utf-8', newline='').read()
        E = C.load(s)
        for e in E:
            b = addb.get(e['id'])
            if not b:
                continue
            have = {t.get('url') for t in e.get('tickets', [])}
            add = [t for t in b['tickets'] if t.get('url') not in have]
            e['tickets'] = e.get('tickets', []) + add
            o.write('足した id%s %s ← 枠%d %s\n' % (e['id'], e.get('name'), len(add), [t.get('type') for t in add]))
        a0, a1, _ = C.locate(s)
        s2 = s[:a0] + C.dump(E, C.is_compact(s), '\r\n') + s[a1:]
        assert len(C.load(s2)) == len(E) and s2.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
    if newb:
        r2 = subprocess.run([PY, 'tools/inject_built.py', D + 'add_pia5_new.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
        o.write('inject rc %d %s %s\n' % (r2.returncode, r2.stdout[-600:], r2.stderr[-300:]))
finally:
    os.remove(LK)
o.close()
print('ok')
