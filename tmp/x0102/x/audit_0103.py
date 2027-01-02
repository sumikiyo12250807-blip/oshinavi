# -*- coding: utf-8 -*-
"""12/25夕：X投稿（12/26発売＝pick_0103.json）の名前でぴあを総ざらいして取りこぼしを拾う（読むだけ）。
tmp/x1206/x/audit_1207.py の形。ぴあを同時2本引かないため、index の鍵を先に取る＝裏の noon25 のぴあの見直し（鍵を取ってから始まる）は総ざらいのあとに回る。
FANY のカード（お笑い235件の多く）はぴあで売っていないので名前を引かない。
出力 tmp/x0102/x/audit_0103.txt"""
import datetime, importlib.util, io, json, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
B = 'tmp/x0102/x/'
LK = 'tmp/x1112/index.lock'
while True:
    if time.localtime().tm_hour>=17: sys.exit(3)
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'audit_0103'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
import atexit
def _end():
    if os.path.exists(LK) and io.open(LK, encoding='utf-8').read() == 'audit_0103':
        os.remove(LK)
    io.open(B + 'audit_0103.done', 'w', encoding='utf-8').write(time.strftime('%H:%M:%S'))
atexit.register(_end)
print(time.strftime('%H:%M:%S'), '鍵を取った → 総ざらい開始', flush=True)
ROOT = os.getcwd()
spec = importlib.util.spec_from_file_location('pma', os.path.join(ROOT, 'tools', 'pia_missing_audit.py'))
pma = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
spec.loader.exec_module(pma)
TODAY = datetime.date.today().isoformat()
evs = pma.load_events()
reg = pma.registered_cds(evs)
excl = pma.load_excluded()
raw = json.load(io.open(B + 'pick_0103.json', encoding='utf-8'))
items = raw if isinstance(raw, list) else raw.get('picks') or raw.get('items') or []
pick_ids = set()
for p in items:
    if isinstance(p, dict) and 'id' in p:
        pick_ids.add(int(p['id']))
    elif isinstance(p, int):
        pick_ids.add(p)
print('pick', len(pick_ids), flush=True)
kws, skipped, seen = [], [], set()
for e in evs:
    if e.get('id') not in pick_ids or 'fany' in json.dumps(e):
        continue
    a = (e.get('artist') or '').strip()
    if not a or a in seen:
        continue
    seen.add(a)
    (kws if pma.good_keyword(a) else skipped).append(a)
io.open(B + 'audit_0103_keywords.txt', 'w', encoding='utf-8').write(
    '引く名前 %d\n%s\n\n外した名前（公演名そのもの・長すぎる・短すぎる欧文）%d\n%s\n' % (
        len(kws), '\n'.join(kws), len(skipped), '\n'.join(skipped)))
print('引く名前 %d ／ 外した名前 %d' % (len(kws), len(skipped)), flush=True)
pma.audit(kws, reg, excl, 5, B + 'audit_0103_state.json', B + 'audit_0103.txt', prior=None, rls_from=None, today=TODAY)
print(time.strftime('%H:%M:%S'), 'done', flush=True)
