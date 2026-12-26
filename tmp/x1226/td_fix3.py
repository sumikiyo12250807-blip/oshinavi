# -*- coding: utf-8 -*-
import datetime, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'


def sub(f, pairs):
    s = io.open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    compile(s, f, 'exec'); io.open(f, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))


def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True)
    print(a[0], r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-300:].strip()); return r.returncode


sub('tools/gate_ticketdive_slots.py', [
    ("        if t.get('saleEnded'):\n", "        if t.get('saleEnded') or ((t.get('date') or '') < today and not t.get('soldout')):   # 締切が過ぎた枠は画面に出ない・ページ側も数えない\n"),
    ("venue and venue not in (e.get('venue') or ''):", "venue and venue.strip() not in (e.get('venue') or ''):"),
])
sub('tools/heal_ticketdive.py', [
    ("            if not b1:\n                break\n            if multi:", "            if not b1:\n                if multi:   # 片方の部だけ受付が終わった＝その部の枠は今のまま残す\n                    keep += [t for t in e.get('tickets') or [] if (t.get('url') or '').endswith('/event/' + u)]\n                continue\n            if multi:"),
    ("        bs, why, bad = [], '', None\n", "        bs, why, bad, keep = [], '', None, []\n"),
    ("        if len(bs) == len(urls):   # 1ページでも空なら触らない\n", "        if bs:\n"),
    ("            if multi:\n                built['name'] = e.get('name')\n                if len({b['date'] for b in bs}) > 1:", "            built['tickets'] += keep\n            if multi:\n                built['name'] = e.get('name')\n                if keep or len({b['date'] for b in bs}) > 1:"),
    ("    return ['会場: %s（%s）→ %s（%s）' % (old, op, e['venue'], e.get('prefecture'))]", "    return ['会場: %s（%s）→ %s（%s）%s' % (old, op, e['venue'], e.get('prefecture'), '' if prefs or not one else ' ⚠️県を確かめる')]"),
])
assert run(['tools/heal_ticketdive.py', '--selftest']) == 0 and run(['tools/gate_ticketdive_slots.py', '--selftest']) == 0
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_fix3'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    assert run(['tools/heal_ticketdive.py', '--ids', '65647', '--apply']) == 0
    print(io.open('tmp/heal_ticketdive_report.txt', encoding='utf-8').read())
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    e = by[72625]   # 会場が恵比寿 → 梅田ODYSSEY（公演名も「in大阪」）
    e['prefecture'] = '大阪'; e['dateLabel'] = e['dateLabel'].replace('東京', '大阪')
    for t in e['tickets']:
        t['type'] = t['type'].replace('（東京 ', '（大阪 ')
    by[60711]['artist'] += '／田中ちえ美'
    p, end, _ = C.locate(h); x = h[:p] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    for i in (72625, 68958, 69320, 70505, 65647):
        print(i, by[i]['dateLabel'], by[i]['venue'], by[i]['prefecture'], [(t['type'], t.get('soldout')) for t in by[i]['tickets']])
finally:
    os.remove(LK)
run(['tools/gate_ticketdive_slots.py', '--ids', '60711,65004,65647,67426,69320,70499,72625,68958', '--report', 'tmp/x1226/td_gate3.txt'])
print(io.open('tmp/x1226/td_gate3.txt', encoding='utf-8').read())
