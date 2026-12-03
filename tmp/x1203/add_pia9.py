# -*- coding: utf-8 -*-
# 12/3 夜の便：X 準備のぴあ総ざらい（tmp/x1203/x/kw_miss.txt）で OSHINAVI に無かった9公演を新着へ
#  ①名前でも OSHINAVI に無いかを確かめる（あれば足さずに報告）②build_pia_entries（鍵の外）③鍵の中で inject_built（genre new＝振り分けで番人を通す）
import io, os, sys, json, time, subprocess, re
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
PY = sys.executable
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1203/'
o = io.open(D + 'add_pia9.txt', 'w', encoding='utf-8')
A = [
 ('2629072', 'さだまさし', ['さだ工務店']),
 ('2636449', '野村萬斎', ['東西狂言会']),
 ('2634740', '中川晃教', ['Brand New Musical Concert', 'Ｂｒａｎｄ Ｎｅｗ']),
 ('2637124', 'SWA', ['新作落語まつり']),
 ('2641301', '柳家小満ん／柳家喬太郎', ['柳家小満ん・柳家喬太郎の会']),
 ('2641416', '柳家喬太郎／柳家三三／タブレット純', ['調布まっぴるま寄席']),
 ('2644603', '三遊亭歌武蔵／柳家喬太郎／三遊亭兼好', ['落語教育委員会']),
 ('2645657', '柳家喬太郎／三遊亭兼好', ['喬太郎・三遊亭兼好 二人会', '喬太郎・兼好']),
 ('2690392', '東京グランド花月', ['東京グランド花月']),
]
s = io.open('index.html', encoding='utf-8', newline='').read()
E = C.load(s)
nid = max(e['id'] for e in E) + 1
cand = []
for cd, art, keys in A:
    hit = [e['id'] for e in E if cd in json.dumps(e, ensure_ascii=False) or any(k in (e.get('name', '') + e.get('artist', '')) for k in keys)]
    if hit:
        o.write('足さない（名前で見つかった）%s %s → %s\n' % (cd, keys[0], hit[:5]))
        continue
    cand.append({'newid': nid, 'artist': art, 'urls': ['https://ticket.pia.jp/pia/event.do?eventCd=' + cd]})
    nid += 1
json.dump(cand, io.open(D + 'add_pia9_cand.json', 'w', encoding='utf-8'), ensure_ascii=False)
o.write('作る %d 件\n' % len(cand))
if cand:
    r = subprocess.run([PY, 'tools/build_pia_entries.py', D + 'add_pia9_cand.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open(D + 'add_pia9_built.json', 'w', encoding='utf-8').write(r.stdout)
    o.write('build rc %d\n%s\n' % (r.returncode, r.stderr[-2500:]))
    try:
        built = json.loads(r.stdout)
    except Exception as e:
        built = []
        o.write('読めない %s\n' % e)
    built = [b for b in built if b.get('tickets')]
    json.dump(built, io.open(D + 'add_pia9_built.json', 'w', encoding='utf-8'), ensure_ascii=False)
    for b in built:
        o.write('作った id%s %s｜%s｜%s %s｜枠%d\n' % (b.get('id'), b.get('name'), b.get('artist'), b.get('venue'), b.get('date'), len(b.get('tickets', []))))
        for t in b['tickets']:
            o.write('   %s %s\n' % (t.get('type'), t.get('date')))
    if built:
        while True:
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_pia9'); os.close(fd); break
            except FileExistsError:
                time.sleep(10)
        try:
            r2 = subprocess.run([PY, 'tools/inject_built.py', D + 'add_pia9_built.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
            o.write('inject rc %d %s %s\n' % (r2.returncode, r2.stdout[-600:], r2.stderr[-300:]))
        finally:
            os.remove(LK)
o.close()
print('ok')
