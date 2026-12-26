# -*- coding: utf-8 -*-
# 番人で残った17枚：道具を直してから作り直し → 公演名2枚・受付を閉じた3枠（販売終了）は手で → 番人
import datetime, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
IDS = '54682,57236,60711,65004,65647,67426,67556,67804,68953,68958,69320,70499,70503,70505,70567,72589,72625'
T = '2026-12-26'; LK = 'tmp/x1112/index.lock'
L = io.open('tmp/x1226/td_fix2.txt', 'w', encoding='utf-8')


def log(s):
    L.write(datetime.datetime.now().strftime('%H:%M:%S ') + s + '\n'); L.flush()


def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True)
    log('%s rc %d %s' % (a[0], r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-600:].strip())); return r.returncode


f = 'tools/heal_ticketdive.py'
s = io.open(f, encoding='utf-8', newline='').read()
a = "e['venue'] = vens[0] if len(vens) == 1 else"
if a in s:   # ほかの売り場の枠もあるカードは会場を差し替えず足すだけ
    s = s.replace(a, "only = all('ticketdive.com' in (t.get('url') or '') for t in e.get('tickets') or [])\n    one = len(vens) == 1 and only\n    e['venue'] = vens[0] if one else".replace('\n', '\r\n' if '\r\n' in s else '\n'))
    s = s.replace("if len(vens) == 1 and prefs and op not in prefs:", "if one and prefs and op not in prefs:")
    compile(s, f, 'exec'); io.open(f, 'w', encoding='utf-8', newline='').write(s)
assert run([f, '--selftest']) == 0 and run(['tools/gate_ticketdive_slots.py', '--selftest']) == 0
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    assert run([f, '--ids', IDS, '--apply']) == 0
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    for i, n in ((67804, '1/13(水) 1部制 TJ Lx NS GP BR RC DA 青ラグ ST LM きる AM みやび ネオ'), (70505, '2026/12/27(日)『プリュ3マン〜年末年始無銭SP〜』')):
        log('名前 %d %s → %s' % (i, by[i]['name'], n)); by[i]['name'] = n
    for i in (68953, 70503, 72589):
        ts = by[i]['tickets']; assert len(ts) == 1
        ts[0].update(soldout=True, soldoutSince=T, saleEnded=True, saleEndedSince=T); log('販売終了 %d' % i)
    p, end, _ = C.locate(h); x = h[:p] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
run(['tools/gate_ticketdive_slots.py', '--ids', IDS, '--report', 'tmp/x1226/td_gate2.txt'])
log('おわり')
