# -*- coding: utf-8 -*-
# 12/30 朝：①期限切れの読み取り（改行のある名前）を正しく直す ②振り分けで止まった新着の枠を売り場の今の状態に ③6950 の会場に duo ④終わった 66785 を外す
import io, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1230/'; LK = 'tmp/x1112/index.lock'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a, n=900):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('##', ' '.join(a)[:110], 'rc', r.returncode, '\n' + r.stdout.strip()[-n:], r.stderr[-400:]); return r
# ①
p = D + 'parse_expired.py'
s = io.open(p, encoding='utf-8').read()
i = s.index('for m in filter(None'); j = s.index('\n', i)
s = s[:i] + r"""for m in filter(None, (re.match(r'  id=(\d+): (.*)\[([^\]]*)\]\s*$', re.split(r'\n(?= {4,}|\s*$|===|⚠|---)', c)[0], re.S) for c in re.split(r'(?m)^(?=  id=\d+: )', txt))):""" + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)
txt = io.open(D + 'expired.txt', encoding='utf-8').read()
o = {int(m.group(1)): m.group(3) for m in re.finditer(r'^  id=(\d+): (.*)\[([^\]]*)\]\s*$', txt, re.M)}
subprocess.run([sys.executable, p], check=True, env=env)
n = {x for v in json.load(io.open(D + 'expired.json', encoding='utf-8')).values() for x in v}
heads = {int(x) for x in re.findall(r'(?m)^  id=(\d+): ', txt)}
print('① 前の読み方', len(o), '新しい読み方', len(n), '前だけ', sorted(set(o) - n), '新しいだけ', sorted(n - set(o)), 'まだ読めない', sorted(heads - n))
# ②
with ThreadPoolExecutor(3) as ex:   # 下見（別々の売り場・読むだけ）
    list(ex.map(lambda a: run(a), [['tools/heal_tiget.py', '--ids', '73520,74075'], ['tools/heal_ticketdive.py', '--ids', '58840,73914'], ['tools/heal_ticketpay.py', '--ids', '68551,70779,70780']]))
def lock():
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'asa_fix'); os.close(fd); return
        except FileExistsError:
            time.sleep(3)
lock()
try:
    run(['tools/heal_tiget.py', '--ids', '73520,74075', '--apply'])
    run(['tools/heal_ticketdive.py', '--ids', '58840,73914', '--apply'])
    run(['tools/heal_ticketpay.py', '--ids', '68551,70779,70780', '--apply'])
    t = io.open('index.html', encoding='utf-8', newline='').read()
    io.open('index.html.bak_1230_asa', 'w', encoding='utf-8', newline='').write(t)
    a, z, E = C.locate(t)
    B = {e['id']: e for e in E}
    e = B[6950]
    if 'duo' not in e['venue']:
        assert e['venue'].endswith('）'); e['venue'] = e['venue'][:-1] + '／duo MUSIC EXCHANGE）'
    e = B[73913]
    for x in ('四葉みるく', 'THE+BETH'):
        if x not in e['artist']:
            e['artist'] += '／' + x
    g = B[66785]; assert g['date'] == '2026-12-20'
    E = [x for x in E if x['id'] != 66785]
    out = t[:a] + C.dump(E, True, '\r\n') + t[z:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and x.strip() != '66785']
    out = out[:mo.start(1)] + ','.join(kp) + out[mo.end(1):]
    assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write(
        '\n- id=66785 %s ／（公演 2026-12-20・「twelveパス所持者」の券種名を期間パスと読んで残っていた・売り場に枠なし・全部売り切れ）\n  - %s\n' % (g['name'], next((x.get('url') for x in g['tickets'] if x.get('url')), None) or (g.get('links') or {}).get('tiget')))
finally:
    os.remove(LK)
with ThreadPoolExecutor(4) as ex:
    list(ex.map(lambda a: run(a, 500), [['tools/gate_tiget_slots.py', '--ids', '73520,74075'], ['tools/gate_ticketdive_slots.py', '--ids', '58840,73913,73914'], ['tools/gate_ticketpay_slots.py', '--ids', '68551,70779,70780'], ['tools/gate_fields.py']]))
