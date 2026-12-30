# 新宿羅生門：e+ の公演ごとの番号（P021001〜014）を読んで飛び先を付け直す（鍵の中で書く）
import html, io, json, os, re, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools'); sys.argv = sys.argv[:1]
import compact_events as C
from eplus_harvest import fetch
LK = 'tmp/x1112/index.lock'; got = {}
for n in range(1, 16):
    u = 'https://eplus.jp/sf/detail/3897440001-P0030005P021%03d' % n
    try: p = fetch(u); p = p if isinstance(p, str) else p[-1]
    except Exception as x: print(n, str(x)[:60]); time.sleep(1.5); continue
    arts = re.findall(r'<article class="block-ticket-article.*?(?=<article class="block-ticket-article|\Z)', p, re.S)
    for a in arts:
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', a)))
        m = re.search(r'2027/(\d+)/(\d+)\(.\) 開演：(\d+:\d+)', t); w = re.search(r'一般発売 受付期間:\S+～2027/(\d+)/(\d+)\(.\)18:00 (\S+)', t)
        if m and w and len(arts) == 1: got[('%s/%s' % m.group(1, 2), m.group(3))] = (u, '%s/%s' % w.group(1, 2), w.group(3))
        print(n, len(arts), m and m.groups(), w and w.groups())
    time.sleep(1.5)
assert len(got) == 13, len(got)
for _ in range(20):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'rashomon'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    text = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(text); e = next(x for x in E if x['id'] == 59119); n = 0
    for t in e['tickets']:
        if t['url'] != 'https://eplus.jp/sf/detail/3897440001': continue
        m = re.search(r'R9年 (\S+?)(?: (\d+:\d+))?公演）〜(\S+) 18:00', t['type'])
        k = [v for (d, h), v in got.items() if d == m.group(1) and (not m.group(2) or h == m.group(2))]
        assert len(k) == 1 and k[0][1] == m.group(3) and k[0][2] == '受付中', (t['type'], k)
        t['url'] = k[0][0]; n += 1
    e['links']['eplus'] = sorted(v[0] for v in got.values())[0]
    s0, end, _ = C.locate(text); out = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    assert C.load(out) == E and '\r\r\n' not in out and n == 13
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out); print('付け直した', n)
finally: os.remove(LK)
