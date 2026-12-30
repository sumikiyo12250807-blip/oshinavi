# 12/30 日替わりの仕上げ：X物語展に日付指定20日分・スカイピース（いまの3枚に e+ の受付・愛知は新しく1枚）・6408／66622 に e+ の受付・優里の出演者 → 番人 → e+ 照合 → commit（push しない）
import datetime, io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; W = 'tmp/x1230/gem30_ep/'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
md = lambda s: '%d/%d' % (int(s[5:7]), int(s[8:10]))
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr[-300:]
X = json.load(io.open(W + 'x3_dates.json', encoding='utf-8')); assert len(X) == 20
sky = {}
for t in json.load(io.open(W + 'sky_built.json', encoding='utf-8'))[0]['tickets']: sky.setdefault(re.search(r'（(\S+)', t['type'])[1], []).append(t)
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gem30_fix'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); B = {e['id']: e for e in E}
    e = B[74231]; assert 'X物語' in e['name'] and len(e['tickets']) == 72
    e['name'] = re.sub(r'\s*<日時指定.*$', '', e['name']); e['date'] = '2027-01-22'; e['dateLabel'] = e['dateLabel'].replace('2027年1月17日(日)', '2027年1月22日(金)'); assert '1月22日(金)' in e['dateLabel']
    for x in X:
        w = x['ws'][0]; assert len(x['ws']) == 1 and w['status'] == 'open'
        e['tickets'].append({'type': '先着一般発売【日付指定】（東京 R9年 %s公演）〜%s %s' % (md(x['ld'][0]['date']), md(w['ed']), w['et']), 'date': w['ed'], 'url': x['u']})
    e = B[74230]; assert '優里' in e['artist']; e['artist'] = '優里／LET ME KNOW／THE ALTO'
    for i, p in ((65933, '北海道'), (69486, '静岡'), (69485, '兵庫')):
        e = B[i]; assert e['prefecture'] == p and not e['links'].get('eplus')
        for t in e['tickets']: t.setdefault('url', e['links']['pia'])   # 売り場が2つになるので、ぴあの枠にも飛び先を書く
        e['tickets'] += sky[p]; e['links']['eplus'] = sky[p][0]['url']
    for i, L in ((6408, [('先着一般発売（東京 R9年 1/30公演）〜1/19 18:00', '2027-01-19', '4573970001-P0030001P021001'), ('先着一般発売（東京 R9年 1/31公演）〜1/20 18:00', '2027-01-20', '4573970001-P0030001P021002')]), (66622, [('先着一般発売（東京 R9年 1/21公演）〜1/17 18:00', '2027-01-17', '4459620009-P0030013P021001')])):
        e = B[i]; assert not e['links'].get('eplus')
        for t in e['tickets']: t.setdefault('url', e['links']['pia'])
        for ty, d, u in L: e['tickets'].append({'type': ty, 'date': d, 'url': 'https://eplus.jp/sf/detail/' + u})
        e['links']['eplus'] = 'https://eplus.jp/sf/detail/' + L[0][2]
    nid = max(B) + 1; m = B[65933]
    E.append({'id': nid, 'artist': 'スカイピース', 'name': 'スカイピース', 'date': '2027-05-01', 'dateLabel': '2027年5月1日(土) 愛知 名古屋ボトムライン', 'venue': '名古屋ボトムライン', 'prefecture': '愛知', 'genre': 'new', '_genre': m['genre'], '_extraGenres': [], 'price': None,
              'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': sky['愛知'][0]['url'], 'amazon': m['links'].get('amazon')}, 'tickets': sky['愛知'], 'verified': True, 'verifiedAt': '2026-12-30'})
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out); out = out[:mo.end(1)] + ', %d' % nid + out[mo.end(1):]
    assert C.load(out) == E; io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
print('カード', len(E), '愛知の番号', nid)
rc, o = run(['node', 'tools/gate_badge_render.js']); print('画面', rc, o.strip()[-200:])
_, g = run([sys.executable, 'tools/gate_fields.py']); print('\n'.join(l for l in g.splitlines() if l.startswith('=== 集計') or re.match(r'  (?:[A-L]|P|S\d|N) id', l)))
print(run([sys.executable, 'tools/gate_dup_cards.py'])[1].strip()[-250:]); print('HEAD比べ', run([sys.executable, 'tmp/heal_head_compare_1805.py'])[1].strip()[-300:])
r2, q = run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '65933,69486,69485,6408,66622,74230,74231,%d' % nid]); print('照合', r2, q.strip()[-900:])
if rc == 0 and r2 == 0:
    io.open(W + 'msg_fix.txt', 'w', encoding='utf-8').write('12/30（commit だけ・公開は昼）：Gemini の日替わり（水曜 YouTuber）＝スカイピースの愛知を新着へ・北海道／静岡／兵庫にイープラスの受付・X物語展に日付指定20日分（会期 1/22 まで）・優里 THE NEXT の出演者・6408／66622 にイープラスの受付\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    print('commit', run([sys.executable, 'tmp/x1112/commit.py', W + 'msg_fix.txt', 'index.html', 'tmp/x1230/gem30.py', 'tmp/x1230/gem30b.py', 'tmp/x1230/gem30_add.py', 'tmp/x1230/gem30e.py', 'tmp/x1230/gem30_fix.py', '.claude/state/alarms_20261230.txt'])[0], time.strftime('%H:%M'))
