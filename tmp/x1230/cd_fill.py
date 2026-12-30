# 音楽のカードに CD のボタン（links.amazon）を足す（12/30 夜 すちこ「CDのボタンがないじゃない」）
#   python cd_fill.py copy          … 同じ歌手・同じジャンルのほかのカードで確かめ済みの CD 検索を写す
#   python cd_fill.py probe [件数] [分] … Amazon で1組ずつ見る（8秒おき・紹介の印なし）→ tmp/amazon_cd_probe.json に貯める
#   python cd_fill.py apply         … 貯めた分のうち CD があった名前をカードに足す
# apply は台帳で ok:true の名前だけ（12/30「ダウト」に「ノー・ダウト」が当たった＝商品名を読んで本人のCDと確かめてから ok を付ける）
import collections, datetime, html, io, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
from amazon_audit import HEADERS, amazon_url
M = set('jpop rock classic jazz enka yougaku chanson anime idol utaite vocaloid kpop hiphop hougaku musicetc'.split())
K = lambda s: re.sub(r'[\s\u3000]', '', unicodedata.normalize('NFKC', html.unescape(s or ''))).lower()
SP = re.compile(r'[／/×、,，]|ほか|他$|\bvs\b| feat|出演|ストリーミング|配信|企画|presents|LIVE|ライブ|ライヴ|コンサート|公演|ツアー|TOUR|Tour|周年|フェス|シリーズ', re.I)
LEDGER, LK = 'tmp/amazon_cd_probe.json', 'tmp/x1112/index.lock'
load = lambda: C.load(io.open('index.html', encoding='utf-8', newline='').read())
def lacks(e): return e.get('verified') and e['genre'] in M and not (e.get('links') or {}).get('amazon')
def query(u): m = re.search(r'[?&]k=([^&]+)', u or ''); return K(re.sub(r'\s*CD$', '', urllib.parse.unquote_plus(m.group(1)))) if m else ''
def write(fn):   # 鍵の中で読み直して書く
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'cd_fill'); os.close(fd); break
        except FileExistsError: time.sleep(5)
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s); done = fn(E)
        if done:
            out = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(out) == E
            f = io.open('index.html', 'w', encoding='utf-8', newline=''); f.write(out); f.close()
        return done
    finally: os.remove(LK)
def put(e, url): L = dict(e.get('links') or {}); L['amazon'] = url; e['links'] = L
mode = sys.argv[1]
if mode == 'copy':
    def fn(E):
        have = {}
        for e in E:
            L = e.get('links') or {}
            if L.get('amazon') and not L.get('amazonLabel') and query(L['amazon']) == K(e.get('artist')): have[(K(e['artist']), e['genre'])] = L['amazon']
        d = []
        for e in E:
            u = have.get((K(e.get('artist')), e['genre']))
            if u and lacks(e): put(e, u); d.append((e['id'], e['artist']))
        return d
    d = write(fn); print('写した', len(d)); print(d[:40])
elif mode == 'apply':
    J = json.load(io.open(LEDGER, encoding='utf-8'))
    def fn(E):
        d = []
        for e in E:
            r = J.get(K(e.get('artist')))
            if r and r['n'] >= 1 and r.get('ok') and lacks(e) and not SP.search(e['artist']): put(e, amazon_url(r['name'], True)); d.append((e['id'], e['artist'], r['n'], r['ex'][:30]))
        return d
    d = write(fn); print('足した', len(d)); [print(x) for x in d]
else:
    J = json.load(io.open(LEDGER, encoding='utf-8')) if os.path.exists(LEDGER) else {}
    lim, mins = int(sys.argv[2]), float(sys.argv[3]); t0 = time.time(); td = datetime.date.today().isoformat()
    n = collections.Counter(); nm = {}; dt = {}
    for e in load():
        if lacks(e) and not SP.search(e['artist']) and len(K(e['artist'])) >= 3 and K(e['artist']) not in J and (e.get('date') or '') >= td:
            k = K(e['artist']); n[k] += 1; nm[k] = unicodedata.normalize('NFKC', e['artist']); dt[k] = min(dt.get(k, '9'), e['date'])
    q = sorted(n, key=lambda k: (-n[k], dt[k])); print('見ていない名前', len(q), flush=True); zero = 0; got = 0
    for k in q[:lim]:
        if time.time() - t0 > mins * 60: break
        c = None
        for t in range(2):   # 0件は間を置いてもう一度（偽の0件）
            try:
                h = urllib.request.urlopen(urllib.request.Request(re.sub(r'&tag=[^&]*', '', amazon_url(nm[k], True)), headers=HEADERS), timeout=25).read().decode('utf-8', 'replace')
            except Exception as x: print('ERR', nm[k], str(x)[:60], flush=True); break
            B = re.split(r'(?=<div[^>]+data-asin="[A-Z0-9]{10}")', h)[1:]; T = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', b, flags=re.S))) for b in B]
            c = [x for x in T if re.search(r'(?<![A-Za-z])CD(?![A-Za-z])', x) and re.search(r'(?<![a-z0-9ァ-ヶ一-龥])' + re.escape(k) + r'(?![a-z0-9ァ-ヶ一-龥])', K(x))]
            if c or t: break
            time.sleep(20)
        if c is None: zero += 1
        else:
            J[k] = {'name': nm[k], 'n': len(c), 'all': len(T), 'ex': (c[0].strip()[:110] if c else ''), 'on': td}; zero = 0 if T else zero + 1; got += bool(c)
            if not T: del J[k]   # 商品が1つも並ばないページ＝止められている疑い。貯めない
            print(len(c), len(T), nm[k], '|', c[0].strip()[:80] if c else '', flush=True); io.open(LEDGER, 'w', encoding='utf-8').write(json.dumps(J, ensure_ascii=False, indent=0))
        if zero >= 5: print('5回続けて読めない＝止める', flush=True); break
        time.sleep(8)
    print('終わり 台帳', len(J), 'CDあり', got, flush=True)
