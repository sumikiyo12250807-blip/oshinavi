# -*- coding: utf-8 -*-
# 記事の独立FCで見つけた取りこぼし：島津亜矢「新しい道」R9年 5/15 千葉 市川市文化会館（ぴあ eventCd=2645504・一般 R9年 1/28 10:00 発売）
# → build_pia_entries で作る（鍵の外）→ 鍵の中で inject_built（新着＝genre new・朝の振り分けで番人を通す）
import io, os, sys, json, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
PY = sys.executable
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1130/art30/'
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
assert not any('2645504' in json.dumps(e, ensure_ascii=False) for e in E), 'もう載っている'
nid = max(e['id'] for e in E) + 1
json.dump([{'newid': nid, 'artist': '島津亜矢', 'urls': ['https://t.pia.jp/pia/event/event.do?eventCd=2645504']}],
          io.open(D + 'ichikawa_cand.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([PY, 'tools/build_pia_entries.py', D + 'ichikawa_cand.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open(D + 'ichikawa_built.json', 'w', encoding='utf-8').write(r.stdout)
built = json.loads(r.stdout)
assert len(built) == 1 and built[0]['id'] == nid and built[0].get('tickets'), ('作れなかった', r.stderr[-500:])
print('作った', nid, built[0].get('name'), built[0].get('venue'), [t.get('type') for t in built[0]['tickets']])
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ichikawa'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    r2 = subprocess.run([PY, 'tools/inject_built.py', D + 'ichikawa_built.json'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('inject rc', r2.returncode, r2.stdout[-300:], r2.stderr[-300:])
finally:
    os.remove(LK)
