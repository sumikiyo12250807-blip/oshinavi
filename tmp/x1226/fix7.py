# -*- coding: utf-8 -*-
# 71917 新日本プロレス＝抜き打ちで売り場の公演名と違うと分かった分（静岡大会 ～NEW JAPAN CUP 2027～）。ぴあのページの題名を読んでから入れる
import html, io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_pia_entries as BP
import compact_events as C
h = BP.fetch('https://t.pia.jp/pia/event/event.do?eventCd=2693151')
print(html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()[:200])
x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h)))
ok = '静岡大会' in x and 'NEW JAPAN CUP 2027' in x
print(ok, [x[max(0, m.start() - 40):m.start() + 80] for m in re.finditer('静岡大会', x)][:3])
if ok:
    LK = 'tmp/x1112/index.lock'
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix7'); os.close(fd); break
        except FileExistsError:
            time.sleep(2)
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s)
        next(e for e in E if e['id'] == 71917)['name'] = '新日本プロレス 静岡大会 ～NEW JAPAN CUP 2027～'
        p, end, _ = C.locate(s); y = s[:p] + C.dump(E, True, '\r\n') + s[end:]
        assert '\r\r\n' not in y and y.rstrip().endswith('</html>')
        io.open('index.html', 'w', encoding='utf-8', newline='').write(y); print('入れた')
    finally:
        os.remove(LK)
