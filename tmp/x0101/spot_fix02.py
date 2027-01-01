# 1/1 抜き打ちの直し その2（組2の分・鍵の中・1回だけ）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix02'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    e = by[64787]; assert e['artist'] == '国立劇場'; e['artist'] = '小倉健太郎／野村萬／金剛永謹'
    e = by[74684]; assert not e['prefecture'] and e['venue'] == 'BEYOND'; e['prefecture'] = '大阪'
    e = by[68053]; assert not e['prefecture']; e['prefecture'] = '東京'
    n = 0
    for e in E:
        if e['name'].startswith('くっきー！「乙女展」in大阪') and e['artist'].startswith('くっきー！「乙女展」in大阪'): e['artist'] = 'くっきー！'; n += 1
    print('乙女展', n); assert n == 26, n
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html'); print('カード', len(E))
finally: os.remove(LK)
