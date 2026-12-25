# -*- coding: utf-8 -*-
# 12/26 05:2x 楽天の3件＝売り場との照合は一致（rakuten_reconcile_1.txt）なのに「出演者の欄が公演名のまま」の知らせだけで外れた → 入れ直す
#  あわせて tmp/x1225/night_extra25.py（今夜の道具の元）＝新着の知らせ（M・R の行）では外さない
import io, json, os, re, subprocess, sys, time, urllib.parse
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'
p = 'tmp/x1225/night_extra25.py'
s = io.open(p, encoding='utf-8', newline='').read()
a = "    bad |= {int(i) for i in re.findall(r'\\bid(\\d+)\\b', t1)} & newset\n".replace('\n', '\r\n' if '\r\n' in s else '\n')
assert s.count(a) == 1
b = a.replace("t1)}", "'\\n'.join(x for x in t1.splitlines() if not re.match(r'\\s*[MR] id\\d+ ', x)))}").rstrip('\r\n') + "   # 🆕12/26 M（出演者の欄が公演名）・R（fes の札）は振り分けで直す知らせ＝外さない（楽天3件が落ちた）" + ('\r\n' if '\r\n' in s else '\n')
s2 = s.replace(a, b); compile(s2, p, 'exec')
io.open(p, 'w', encoding='utf-8', newline='').write(s2)
R = json.load(io.open('tmp/x1225/extra_n/rk_put.json', encoding='utf-8'))
for e in R:
    if e['name'].startswith('廻花'):
        e['artist'] = '廻花'
        e['links']['amazon'] = 'https://www.amazon.co.jp/s?k=' + urllib.parse.quote('廻花 CD') + '&i=specialty-aps&srs=26200021051&tag=oshinavi0a-22'
    if 'Ｆリーグ' in e['name']:
        e['prefecture'] = '東京・神奈川'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'put_rk26'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    assert not re.search('rtvfle1|rt4t404|rty6g68', h), 'もう載っている'
    lb = json.load(io.open('.claude/state/last_batch.json', encoding='utf-8'))['batches']
    n = max([e['id'] for e in C.load(h)] + [x.get('id_to') or 0 for x in lb]) + 1
    for i, e in enumerate(R):
        e['id'] = n + i
    json.dump(R, io.open('tmp/x1226/rk_put26.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for c in (['tools/inject_built.py', 'tmp/x1226/rk_put26.json'], ['tools/compact_events.py', '--apply']):
        r = subprocess.run([sys.executable] + c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
        print(c[0], r.returncode, r.stdout[-300:], r.stderr[-300:]); assert r.returncode == 0
finally:
    os.remove(LK)
h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
no = re.findall(r'\d+', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h).group(1))
print('カード', len(E), '新着', sum(e['genre'] == 'new' for e in E), 'NEW_ORDER', len(no), 'CRCRLF', h.count('\r\r\n'), h.rstrip().endswith('</html>'), [e['id'] for e in R])
