# フラカンが出る、載っていなかった3公演を新着に入れる（売り場＝イープラスの各ページを 12/29 に読んだとおり）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
U = 'https://eplus.jp/sf/detail/'
S = lambda t, d, u, **k: dict({'type': t, 'date': d, 'url': U + u}, **k)
SO = {'soldout': True, 'soldoutSince': '2026-12-29'}
def card(artist, name, date, label, venue, pref, url, tk):
    return {'id': 0, 'artist': artist, 'name': name, 'date': date, 'dateLabel': label, 'venue': venue, 'prefecture': pref, 'genre': 'new', 'price': None,
            'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': U + url, 'amazon': None}, 'tickets': tk, 'verified': True, 'verifiedAt': '2026-12-29'}
W = '桜島多目的広場特設ステージ(桜島溶岩グラウンド横)'
CAST = 'RHYMESTER × SOIL&"PIMP"SESSIONS／THE BACK HORN／プッシュプルポット／KOTORI／Nikoん／bacho／人性補欠／GLARE SOUNDS PROJECTION／スプートニク／The Jobs／Wiθ／シングルコイルシンドローム／Tear drop／ともそだちBAND／LIFESTYLE／TRASH(宮崎)／LOT SPiRiTS(福岡)／呂色／たま／eff／SIXTH SCENCE／Roots Rockin’／DJ M SIZE／レキシ／フラワーカンパニーズ／四星球／the band apart／Tonto／THE ACOUSTICS／Noisy Laf／花想い／BACKSKiD／その日暮らし／THE LITTLE BITCH／カニカニロックンロール(宮崎)／椿井紗代／龍翔'
N = [
 card('フラワーカンパニーズ', 'フラワーカンパニーズ大晦日ライブ「ヤングデーゲーム’26」', '2026-12-31', '2026年12月31日(木) 東京 FEVER', 'FEVER', '東京', '4634250001-P0030001P021001',
      [S('先着一般発売（東京 12/31公演）〜12/30 18:00', '2026-12-30', '4634250001-P0030001P021001', **SO)]),
 card('卓真(10-FEET) in NANNINKA BAND／フラワーカンパニーズ', 'THE SUN ALSO RISES vol.432', '2027-02-17', '2027年2月17日(水) 神奈川 F.A.D YOKOHAMA', 'F.A.D YOKOHAMA', '神奈川', '4640370001-P0030001P021001',
      [S('先着一般発売（神奈川 R9年 2/17公演）〜2/16 18:00', '2027-02-16', '4640370001-P0030001P021001', **SO)]),
 card(CAST, 'WALK INN FES! 2027 IN桜島', '2027-04-04', '2027年4月3日(土)〜2027年4月4日(日) 鹿児島 ' + W, W, '鹿児島', '3259940001-P0030009P021003',
      [S('先着<入場券>一般発売（2日通し）（鹿児島 R9年 4/3〜4/4公演）〜4/2 23:59', '2027-04-02', '3259940001-P0030009P021003'),
       S('先着<宿泊テント券>一般発売（2日通し）（鹿児島 R9年 4/3〜4/4公演）〜4/2 23:59', '2027-04-02', '3259940001-P0030009P021003'),
       S('先着<入場券>一般発売（鹿児島 R9年 4/3公演）〜4/2 23:59', '2027-04-02', '3259940001-P0030009P021001'),
       S('先着<入場券>一般発売（鹿児島 R9年 4/4公演）〜4/3 23:59', '2027-04-03', '3259940001-P0030009P021002')])]
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fk_new'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    assert not any(e['links']['eplus'].split('-P')[0] in s for e in N), 'もう入っている'
    a, z, E = C.locate(s)
    lb = json.load(io.open('.claude/state/last_batch.json', encoding='utf-8'))['batches']
    nid = max([e['id'] for e in E] + [b.get('id_to') or 0 for b in lb])
    for e in N: nid += 1; e['id'] = nid; E.append(e)
    new = s[:a] + C.dump(E, True) + s[z:]
    mo = re.search(r'(NEW_ORDER\s*=\s*)\[([0-9,\s]*)\]', new); cur = [int(x) for x in re.findall(r'\d+', mo.group(2))]
    new = new[:mo.start()] + mo.group(1) + '[' + ', '.join(map(str, cur + [e['id'] for e in N])) + ']' + new[mo.end():]
    E3 = C.load(new); assert E3 == E and '\r\r\n' not in new
    assert {e['id'] for e in E if e['genre'] == 'new'} == set(cur) | {e['id'] for e in N}, '新着と並びがずれている'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
ids = ','.join(str(e['id']) for e in N); print('IDS', ids)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for c in ([sys.executable, 'tools/reconcile_eplus.py', '--ids', ids], [sys.executable, 'tools/gate_fields.py'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('##', c[1], 'rc', r.returncode, r.stdout[-700:], r.stderr[-200:])
