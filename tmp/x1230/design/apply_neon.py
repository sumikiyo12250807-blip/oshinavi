# 「トリプルネオン」を本番の index.html に入れる（12/30 すちこ「この感じでいいわ 売り場のボタンは下のままで」）
#  色＝css/neon.css（この道具が t.css から作る）・絵＝img/neon_*.webp。戻す時は index.html の <link … neon.css> の1行を消せば色は元どおり
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
from PIL import Image, ImageEnhance
DL = 'C:/Users/user/Downloads/design1230_'
for n, w, b in (('street', 1000, 1.35), ('lights', 560, 1.1), ('scenes', 560, 1.15)):
    im = ImageEnhance.Brightness(Image.open(DL + n + '.jpg').convert('RGB')).enhance(b); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save('img/neon_%s.webp' % n, quality=80, method=6); print(n, os.path.getsize('img/neon_%s.webp' % n) // 1024, 'KB')
c = io.open('tmp/x1230/design/themes/t.css', encoding='utf-8').read()
c = c.replace("*, *::before, *::after { transition:none !important; animation:none !important; }\n", '').split('/* 本番では付けない')[0]
c = c.replace('tmp/x1230/design/street.jpg', '../img/neon_street.webp').replace('tmp/x1230/design/lights.jpg', '../img/neon_lights.webp').replace('.hero h1 { ', '.hero h1 { animation:none; ').replace('.event-card:nth-child(4n+2) .card-body::before { background-position:100% 0; } .event-card:nth-child(4n+3) .card-body::before { background-position:0 100%; } .event-card:nth-child(4n) .card-body::before { background-position:100% 100%; }', '@@')
assert c.count('@@') == 1 and 'tmp/' not in c
MUSIC = 'jpop rock classic jazz enka yougaku chanson anime idol utaite vocaloid kpop hiphop club hougaku musicfes musicetc douyou fes dinnershow youtuber vtuber tiktoker fanevent'.split()
SPORT = 'sports baseball soccer basketball volleyball'.split(); MIC = 'owarai kaidan talkshow'.split(); PARK = 'kids art hanabi gourmet gakusai event parking game'.split()
sel = lambda L: ':is(' + ','.join('[data-genre="%s"]' % g for g in L) + ')'
pic = '''/* 絵＝音楽は照明4種・スポーツは競技場・お笑い/怪談/トークはマイク・おでかけは観覧車・それ以外（舞台ほか）は幕 */
.card-body::before { background-image:url(../img/neon_scenes.webp); }
.event-card%s .card-body::before { background-position:100%% 0; }
.event-card%s .card-body::before { background-position:0 100%%; }
.event-card%s .card-body::before { background-position:100%% 100%%; }
.event-card%s .card-body::before { background-image:url(../img/neon_lights.webp); background-position:0 0; }
''' % tuple(map(sel, (SPORT, MIC, PARK, MUSIC)))
for k, p in (('4n+2', '100% 0'), ('4n+3', '0 100%'), ('4n', '100% 100%')): pic += '.event-card%s:nth-child(%s) .card-body::before { background-position:%s; }\n' % (sel(MUSIC), k, p)
c = c.replace('@@', pic)
c = re.sub(r'(?m)(^|\} )\.pickup', r'\1body .pickup', c)   # 記事の枠は本文の中にも <style> がある＝それより強くする
c += '''/* 売り場のボタン＝大きな横長・場所はいちばん下のまま（1つなら横いっぱい・2つ以上は並ぶ）・押すと沈む */
.ticket-links { width:100%; }
.ticket-link-btn.neon-go { flex:1 1 45%; max-width:560px; justify-content:center; padding:13px 12px; border-radius:99px; font-size:17px; font-weight:900; letter-spacing:1px; color:#fff; text-shadow:0 1px 2px rgba(0,0,0,.5); background:linear-gradient(90deg,#d91391,#8a45c4 50%,#067f98); border:1.5px solid #dff; box-shadow:-3px 0 12px rgba(255,47,180,.55),3px 0 12px rgba(25,230,255,.55); transition:transform .06s ease; -webkit-tap-highlight-color:transparent; }
.ticket-link-btn.neon-go:hover { opacity:1; transform:none; } .ticket-link-btn.neon-go:active { transform:translateY(3px); }
.event-concert-date { display:block; } #searchInput:placeholder-shown { padding-right:12px; }
@media (max-width:440px) { .hero h1 { font-size:32px; } #searchInput { padding-left:46px; } #searchInput::placeholder { font-size:14.5px; } .card-body { padding-left:122px; } .card-body::before { width:94px; height:84px; }
  body .pickup a.pk-item { padding-left:102px; padding-right:20px; } body .pickup a.pk-item::before { width:90px; height:64px; } .ticket-link-btn.neon-go { font-size:15.5px; } }
@media (min-width:701px) { .hero { padding:120px 24px 130px; background-size:auto,auto,cover; background-position:0 0,0 0,center 12%; } .hero h1 { font-size:46px; } .hero h1 br { display:none; } .controls { max-width:1000px; margin:0 auto; } .pickup { max-width:1000px; }
  .event-info { min-width:0; } .card-body { padding-left:170px; min-height:132px; } .card-body::before { width:138px; height:112px; } }
'''
os.makedirs('css', exist_ok=True); io.open('css/neon.css', 'w', encoding='utf-8', newline='\n').write(c)
LK = 'tmp/x1112/index.lock'; t0 = time.time()
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'neon'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 60: sys.exit('鍵が空かない')
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); n0 = len(s); E = C.load(s)
    if 'css/neon.css' in s: sys.exit('もう入っている（色だけ作り直した）')
    def rep(a, b):
        global s
        a = a.replace('\n', '\r\n') if '\r\n' in s else a; b = b.replace('\n', '\r\n') if '\r\n' in s else b
        assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
    rep('</style>\n</head>', '</style>\n<link rel="stylesheet" href="css/neon.css?v=1230b"><!-- 12/30 すちこ「この感じでいいわ」＝トリプルネオン。この1行を消すと元の色 -->\n</head>')
    rep('<h1>推しの<span>ライブ</span>を見逃さない！</h1>', '<h1>推しの<span>ライブ</span>を<br>見逃さない！</h1>')
    for a, b in (('GENRE', 'ジャンル'), ('STATUS', '発売状況'), ('AREA', 'エリア')): rep('<span class="filter-label">%s</span>' % a, '<span class="filter-label">%s</span>' % b)
    i = s.index('<section class="pickup" id="pickup">'); j = s.index('</section>', i) + len('</section>'); sec = s[i:j]; s = s[:i] + s[j:]
    k = s.index('<main>'); s = s[:k] + sec + '\r\n\r\n' + s[k:]   # 記事は検索・ジャンルの下
    rep('      return `<a class="ticket-link-btn ${d.cls}${btnImgCls(label)}"', '      // 12/30 すちこ「売り場のボタンは下のままで」＝形だけ大きな横長（css/neon.css）\n      if (VENDOR_TICKET_KEYS.includes(d.key)) return `<a class="ticket-link-btn neon-go" href="${_href}" target="_blank" rel="noopener">${label}${d.key === "official" ? "" : "で見る"} 〉</a>`;\n      return `<a class="ticket-link-btn ${d.cls}${btnImgCls(label)}"')
    rep('.sort((x, y) => (y.includes(" btn-wide") ? 1 : 0) - (x.includes(" btn-wide") ? 1 : 0))', '.sort((x, y) => (y.includes(" btn-wide") ? 2 : y.includes(" neon-go") ? 0 : 1) - (x.includes(" btn-wide") ? 2 : x.includes(" neon-go") ? 0 : 1))')
    assert C.load(s) == E and s.count('id="pickup"') == 1
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s); print('入れた', len(s) - n0)
finally: os.remove(LK)
