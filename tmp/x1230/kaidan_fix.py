# 12/30 夜 すちこ「怪が付いてたら怪談だよ」「怪談のステージの絵を怖い絵にして」
import io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
def rep(p, a, b):
    s = io.open(p, encoding='utf-8', newline='').read()
    if b in s: return
    assert s.count(a) == 1, (p, a, s.count(a)); io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
# ① 毎日の道具にも覚えさせる（「怪」＝怪談。怪人・怪獣・怪しい などは別物）
T = 'tools/fill_genre_keywords.py'
rep(T, "    ('kaidan', r'怪談|怪異', None, 'na'),",
    "    ('kaidan', r'怪談|怪異', None, 'na'),\n    # 🆕12/30 すちこ「怪が付いてたら怪談だよ」（西田どらやきの怪研部・ブクロ二人怪）。オペラ座の怪人・怪獣・怪しい集まり などは別物なので外す\n    ('kaidan', r'怪', r'怪人|怪獣|怪しい|怪しげ|怪物|怪我|怪力|怪盗|怪傑|怪演|妖怪|呪怪列島', 'n'),")
rep(T, "            if re.search(pat, t2):", "            if re.search(pat, t2) and not any(x is e for x in out[g]):")
# ② カードに怪談の印と、新着3枚の振り分け
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kaidan_fix'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a = 'data-genre="${ev.genre}"'; b = a + '${eventGenres(ev).includes("kaidan") ? " data-kaidan" : ""}'
    if b not in s: assert s.count(a) == 1; s = s.replace(a, b)
    s0, end, _ = C.locate(s); E = C.load(s); moved = []
    for e in E:
        if e['id'] in (72722, 66917, 73965) and e['genre'] == 'new':
            e['genre'] = 'kaidan'; x = e.get('_genre')
            if x: e['extraGenres'] = [x]
            moved.append(e['id'])
    s = s[:s0] + C.dump(E, True, '\r\n') + s[end:]
    m = re.search(r'NEW_ORDER = \[([\d,\s]*)\]', s); o = [x.strip() for x in m.group(1).split(',') if x.strip()]
    n = [x for x in o if int(x) not in moved]; s = s[:m.start(1)] + ','.join(n) + s[m.end(1):]
    assert C.load(s) == E and '\r\r\n' not in s
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s); print('振り分けた', moved, '新着の並び', len(o), '→', len(n))
finally: os.remove(LK)
