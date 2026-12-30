# 12/30 夜 すちこ「ひとつひとつ画像を作って張り付けて」＝ジャンルごとの絵。tiles/<名前>.png（切り出し済み）を1枚の img/neon_genres.webp にまとめ、カードに data-scene を付ける
#   python scenes.py cut <元の絵> <名前,名前,名前,名前>  … 2×2 の絵を4枚に切る（名前1つなら切らない）
#   python scenes.py apply <版の印>                      … まとめて css と index.html に入れる（絵がないジャンルは今までの絵のまま）
import io, os, re, sys, time
from PIL import Image, ImageOps
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1230/design/tiles/'; os.makedirs(D, exist_ok=True); W, H = 300, 230
if sys.argv[1] == 'cut':
    im = Image.open(sys.argv[2]).convert('RGB'); ns = sys.argv[3].split(',')
    for i, n in enumerate(ns):
        w, h = im.size
        t = im if len(ns) == 1 else im.crop((i % 2 * w // 2 + 6, i // 2 * h // 2 + 6, (i % 2 + 1) * w // 2 - 6, (i // 2 + 1) * h // 2 - 6))
        ImageOps.fit(t, (W, H), Image.LANCZOS).save(D + n + '.png')
    print('切った', ns, im.size); sys.exit()
VER = sys.argv[2]
SAME = {'hougaku': 'dento', 'vtuber': 'haishin', 'youtuber': 'haishin', 'tiktoker': 'haishin'}   # 同じ絵を使うジャンル
ns = sorted(f[:-4] for f in os.listdir(D) if f.endswith('.png')); R = (len(ns) + 3) // 4
sh = Image.new('RGB', (W * 4, H * R)); css = ['/* 12/30 夜 すちこ「ひとつひとつ画像を作って張り付けて」＝ジャンルごとの絵（tmp/x1230/design/scenes.py が書く） */']
q = lambda n: '.event-card[data-scene="%s"][data-id][data-genre][data-scene]:nth-child(n) .card-body::before' % n
for i, n in enumerate(ns):
    sh.paste(Image.open(D + n + '.png'), (i % 4 * W, i // 4 * H))
    sel = ','.join(q(x) for x in [n] + [k for k, v in SAME.items() if v == n])
    css.append('%s { background-image:url(../img/neon_genres.webp?v=%s); background-size:400%% %d%%; background-position:%.4g%% %.4g%%; }' % (sel, VER, R * 100, i % 4 / 3 * 100, i // 4 / max(R - 1, 1) * 100))
sh.save('img/neon_genres.webp', quality=74, method=6); io.open('css/neon_genres.css', 'w', encoding='utf-8', newline='\n').write('\n'.join(css) + '\n')
LK = 'tmp/x1112/index.lock'
for _ in range(100):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'scenes'); os.close(fd); break
    except FileExistsError: time.sleep(1)
else: sys.exit('鍵が空かない＝' + io.open(LK).read())
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s1 = s
    a = '(eventGenres(ev).includes("kaidan") ? " 怪談" : "")'
    if ' キッズ こども' not in s: assert s.count(a) == 1; s = s.replace(a, a + ' + (eventGenres(ev).includes("kids") ? " キッズ こども 子ども 子供" : "")')
    a = '${eventGenres(ev).includes("kaidan") ? " data-kaidan" : ""}'
    if a in s: s = s.replace(a, '\r\n           data-scene="${sceneOf(ev)}"')
    if 'function sceneOf' not in s:
        a = '  function eventGenres(ev) {'; assert s.count(a) == 1
        s = s.replace(a, '''  // 🆕2026-12-30 すちこ「ひとつひとつ画像を作って張り付けて」＝カードの絵。中身がはっきり決まるジャンルは足しジャンルでも優先・配信だけのカードは配信の絵
  function sceneOf(ev) {
    const g = eventGenres(ev);
    const hit = ["kaidan","2.5ji","iceshow","circus","takarazuka","hanabi","seiyuu"].find(x => g.includes(x));
    if (hit) return hit;
    if (ev._isStream && (STREAM_VENUE_RE.test(ev.venue || "") || (ev.tickets || []).every(t => STREAM_TICKET_RE.test(t.type || "")))) return "haishin";
    return ev.genre === "new" ? (ev._genre || "new") : ev.genre;
  }

'''.replace('\n', '\r\n') + a)
    m = re.search(r'<link rel="stylesheet" href="css/neon_v2\.css[^\r\n]*', s); assert m
    s = re.sub(r'\r\n[ \t]*<link rel="stylesheet" href="css/neon_genres\.css[^\r\n]*', '', s)
    s = s.replace(m.group(0), m.group(0) + '\r\n  <link rel="stylesheet" href="css/neon_genres.css?v=%s"><!-- 12/30 ジャンルごとの絵 -->' % VER)
    import compact_events as C
    assert C.load(s) == C.load(s1) and '\r\r\n' not in s
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
finally: os.remove(LK)
print('入れた', len(ns), ns, os.path.getsize('img/neon_genres.webp'))
