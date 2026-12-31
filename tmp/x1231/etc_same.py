# 宝塚3・チケットボード1（高嶋ちさ子 川口は 65552・66013 にある＝外す）・e+ HERO'S SINGALONG FESTIVAL を足す → 番人
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print(' '.join(a)[:80], r.returncode, r.stdout[-500:], r.stderr[-400:]); return r.returncode
J = json.load(io.open('tmp/x1230/ov_n/b_tickebo.json', encoding='utf-8')); L = J['entries'] if isinstance(J, dict) else J
L = [e for e in L if '高嶋ちさ子' not in e['name']]
if isinstance(J, dict): J['entries'] = L
else: J = L
json.dump(J, io.open('tmp/x1231/tb_built.json', 'w', encoding='utf-8'), ensure_ascii=False)
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    rd = lambda: io.open('index.html', encoding='utf-8', newline='').read()
    b = {e['id'] for e in C.load(rd())}
    run(['tools/inject_takarazuka.py', 'tmp/x1230/ov_n/b_takarazuka.json', '--apply']); tk = sorted({e['id'] for e in C.load(rd())} - b)
    run(['tools/inject_tickebo.py', 'tmp/x1231/tb_built.json', '--apply']); tb = sorted({e['id'] for e in C.load(rd())} - b - set(tk))
    s = rd(); s0, end, _ = C.locate(s); E = C.load(s); nid = max(e['id'] for e in E) + 1; U = 'https://eplus.jp/sf/detail/3574690002-P0030080P02100'
    assert not any("SINGALONG FESTIVAL" in e['name'] for e in E)
    E.append({'id': nid, 'artist': 'Arakezuri／Sunny Girl／the paddles／プッシュプルポット／Organic Call／NELKE／WOMCADOLE', 'name': 'HERO’S SINGALONG FESTIVAL 2027', 'date': '2027-02-07', 'dateLabel': '2027年2月6日(土)〜2027年2月7日(日) 滋賀 滋賀U★STONE', 'venue': '滋賀U★STONE', 'prefecture': '滋賀', 'genre': 'rock', 'price': None,
              'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': U + '2', 'amazon': None},
              'tickets': [{'type': '先着一般発売（滋賀 R9年 2/6 16:00公演）〜2/5 20:00', 'date': '2027-02-05', 'url': U + '1', 'soldOut': True}, {'type': '先着一般発売（滋賀 R9年 2/7 16:00公演）〜2/6 20:00', 'date': '2027-02-06', 'url': U + '2'}],
              'verified': True, 'verifiedAt': '2026-12-31', '_genreBy': 'e+ のページのジャンル「ロック・バンド・インディーズ」', '_extraGenres': ['fes']})
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E and '\r\r\n' not in n; io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally: os.remove(LK)
print('宝塚', tk, 'チケットボード', tb, 'e+', nid); json.dump(tk + tb + [nid], io.open('tmp/x1231/etc_ids.json', 'w'))
for e in E:
    if e['id'] in tk + tb: print(e['id'], e['genre'], e['name'][:50], e['dateLabel'], e['venue'], [t['type'] for t in e['tickets']])
run(['tools/gate_takarazuka_slots.py', '--ids', ','.join(map(str, tk))]); run(['tools/gate_tickebo_slots.py', '--ids', ','.join(map(str, tb))]); run(['tools/reconcile_eplus.py', '--ids', str(nid)])
