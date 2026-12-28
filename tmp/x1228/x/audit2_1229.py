# -*- coding: utf-8 -*-
"""12/25夕：X投稿（12/26発売＝pick_1229.json）の名前でぴあを総ざらいして取りこぼしを拾う（読むだけ）。
tmp/x1206/x/audit_1207.py の形。ぴあを同時2本引かないため、index の鍵を先に取る＝裏の noon25 のぴあの見直し（鍵を取ってから始まる）は総ざらいのあとに回る。
FANY のカード（お笑い235件の多く）はぴあで売っていないので名前を引かない。
出力 tmp/x1228/x/audit2_1229.txt"""
import datetime, importlib.util, io, json, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
B = 'tmp/x1228/x/'
LK = 'tmp/x1112/index.lock'
while True:
    if time.localtime().tm_hour>=17: sys.exit(3)
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'audit2_1229'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
import atexit
def _end():
    if os.path.exists(LK) and io.open(LK, encoding='utf-8').read() == 'audit2_1229':
        os.remove(LK)
    io.open(B + 'audit2_1229.done', 'w', encoding='utf-8').write(time.strftime('%H:%M:%S'))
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
raw = json.load(io.open(B + 'pick_1229.json', encoding='utf-8'))
items = raw if isinstance(raw, list) else raw.get('picks') or raw.get('items') or []
pick_ids = set()
for p in items:
    if isinstance(p, dict) and 'id' in p:
        pick_ids.add(int(p['id']))
    elif isinstance(p, int):
        pick_ids.add(p)
print('pick', len(pick_ids), flush=True)
kws = ['佐賀バルーナーズ', '京都ハンナリーズ', '三重県アンサンブルコンテスト', '三遊亭兼好', '桂文我', '入船亭扇兆', '林家染二', 'ザ・クロマニヨンズ', '高木フトシ', '大たまごっち展', 'にしむらゆうじ', 'わんちゃんわんわんねこにゃんにゃん', 'a flood of circle', 'Appare!', 'スプスラッシュ']
skipped = []
print('引く名前 %d ／ 外した名前 %d' % (len(kws), len(skipped)), flush=True)
pma.audit(kws, reg, excl, 5, B + 'audit2_1229_state.json', B + 'audit2_1229.txt', prior=None, rls_from=None, today=TODAY)
print(time.strftime('%H:%M:%S'), 'done', flush=True)
