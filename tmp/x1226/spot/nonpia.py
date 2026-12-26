# -*- coding: utf-8 -*-
# 抜き打ち 12/26：58853＝チケットダイブの出演者を足す／67487・72611・62164＝会場 HOP THEATRE（姫路市）の県＝兵庫
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot26'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/heal_ticketdive.py', '--ids', '58853', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.returncode, r.stdout[-500:], r.stderr[-300:])
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    for e in E:
        if e['id'] in (67487, 72611, 62164):
            assert e['venue'] == 'HOP THEATRE' and not e['prefecture']
            e['prefecture'] = '兵庫'
            e['dateLabel'] = e['dateLabel'].strip() + ' 兵庫'
            for t in e['tickets']:
                t['type'] = re.sub(r'（(?=\d+/\d+公演）)', '（兵庫 ', t['type'], count=1)
            e['_review'] = re.sub(r'( / )?県：住所[^/]*（推測しない）', '', e.get('_review') or '')
            if not e['_review']:
                e.pop('_review')
            print(e['id'], e['dateLabel'], [t['type'] for t in e['tickets']])
        if e['id'] == 44234:
            assert e['artist'] == '中村大史'; e['artist'] = '中村大史／優河／奥貫史子／竹内理恵／鈴木知聖／堀米綾／かわぐちシンゴ'
        if e['id'] == 55913:
            assert e['artist'] == 'MARIMBA RETREAT CONCERT'; e['artist'] = '加納三栄子／Marimba Duo Rin／加納里奈／池田祐子／宮野下シリュウ／新田吏央'
        if e['id'] == 58853:
            print(e['artist'], len(e['tickets']))
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x); print('書いた')
finally:
    os.remove(LK)
