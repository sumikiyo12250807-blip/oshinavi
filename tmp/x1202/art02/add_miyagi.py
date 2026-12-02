# -*- coding: utf-8 -*-
# 記事の材料で見つけた取りこぼし：山里亮太の140 宮城公演～松島の月先ず心にかかりて～ R9年 2/7 多賀城（e+ 1888300001・12/5 10:00 一般発売）
#  e+ の検索の中の公演データで見つけた詳しいページ2本 → tools/eplus_harvest.py build で作る（鍵の外）→ 鍵の中で inject_built（新着＝genre new・振り分けで番人を通す）
#  （x1130/art30/add_ichikawa.py の形）
import io, os, sys, json, time, shutil, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
PY = sys.executable
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1202/art02/'
o = io.open(D + 'add_miyagi.txt', 'w', encoding='utf-8')
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
assert not any('1888300001' in json.dumps(e) for e in E), 'もう載っている'
nid = max(e['id'] for e in E) + 1
T = '山里亮太の140 宮城公演～松島の月先ず心にかかりて～'
cand = [{'eid': '1888300001', 'url': 'https://eplus.jp/sf/detail/1888300001-P0030028P021001', 'date': '2027/2/7(日)', 'title': T, 'status': '受付前', 'in_db': False},
        {'eid': '1888300001', 'url': 'https://eplus.jp/sf/detail/1888300001-P0030029P021001', 'date': '2027/2/7(日)', 'title': T, 'status': '受付前', 'in_db': False}]
json.dump(cand, io.open(D + 'miyagi_cand.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([PY, 'tools/eplus_harvest.py', 'build', str(nid), D + 'miyagi_cand.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('build rc %d\n%s\n%s\n' % (r.returncode, r.stdout[-2000:], r.stderr[-800:]))
shutil.copy('tmp/eplus_built.json', D + 'miyagi_built.json')
built = json.load(io.open(D + 'miyagi_built.json', encoding='utf-8'))
o.write('作った %s\n' % json.dumps([{k: b.get(k) for k in ('id', 'name', 'artist', 'venue', 'prefecture', 'date', 'tickets')} for b in built], ensure_ascii=False))
assert built and all(b.get('tickets') for b in built), '作れなかった'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_miyagi'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    r2 = subprocess.run([PY, 'tools/inject_built.py', D + 'miyagi_built.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('inject rc %d %s %s\n' % (r2.returncode, r2.stdout[-500:], r2.stderr[-300:]))
finally:
    os.remove(LK)
o.close()
print('ok')
