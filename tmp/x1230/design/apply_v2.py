# トリプルネオン v2 を本番へ（12/30 夜 すちこ「だいぶいい感じ 書き換えれる？」）。index.html の部品・css/neon_v2.css・絵2枚・tools/pickup_list.py
# 2回目からは css と絵だけ作り直す（index.html はもう入っていれば触らない）
import io, os, re, sys, time
from urllib.parse import quote
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1230/design/'
import compact_events as C
from PIL import Image
VER = sys.argv[1] if len(sys.argv) > 1 else '1230v2a'
Image.open(D + 'v2_street.jpg').save('img/neon_street2.webp', quality=74, method=6)
Image.open(D + 'v2_lights.jpg').save('img/neon_lights2.webp', quality=76, method=6)

def frame(k1, k2):   # 光る二重の枠（9つに切って伸ばす）
    def o(m, k): a, b = m, 120 - m; return f'M{a+k} {a}H{b-k}L{b} {a+k}V{b-k}L{b-k} {b}H{a+k}L{a} {b-k}V{a+k}Z'
    g = ''.join(f'<path d="{o(12,22)}" fill="none" stroke="{k1}" stroke-width="{w}" opacity="{a}"/>' for w, a in ((15, .09), (11, .13), (7, .24)))
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">{g}<path d="{o(12,22)}" fill="#050a14" stroke="{k1}" stroke-width="2.6"/><path d="{o(18,18)}" fill="none" stroke="{k2}" stroke-width="1.2" opacity=".85"/></svg>'
    return 'url("data:image/svg+xml,' + quote(s, safe="/:=' ,") + '")'
P, CY, G = '#ff2fb4', '#19e6ff', '#4dff2e'
CSS = '''/* トリプルネオン v2（12/30 すちこ「だいぶいい感じ 書き換えれる？」）＝部品ごと作り直した分。neon.css のあとに読む。作り方 tmp/x1230/design/apply_v2.py */
body { background:#03050b; position:relative; }
body::after { content:''; position:fixed; inset:0; pointer-events:none; z-index:900; border:2px solid transparent; border-image:linear-gradient(180deg,var(--p),var(--c) 50%,var(--g)) 1; box-shadow:inset 0 0 18px rgba(255,47,180,.35); }
body::before { content:''; position:absolute; left:0; right:0; top:50px; height:690px; z-index:-1; background:linear-gradient(180deg,rgba(3,5,11,0) 0,rgba(3,5,11,0) 45%,rgba(3,5,11,.45) 54%,rgba(3,5,11,.68) 68%,rgba(3,5,11,.88) 82%,#03050b 90%),radial-gradient(ellipse 38% 15% at 48% 21%,rgba(3,5,11,.5),transparent),url(../img/neon_street2.webp) 43% -40px/max(132vw,570px) auto no-repeat; }
header { background:rgba(3,5,11,.88); border-image:none; border-bottom:1px solid rgba(25,230,255,.35); }
.hero { background:none; padding:64px 14px 14px; }
.hero h1 { font-size:41px; line-height:1.24; letter-spacing:0; font-weight:900; background:linear-gradient(180deg,#fff 55%,#ffd1f0); -webkit-background-clip:text; background-clip:text; -webkit-text-fill-color:transparent; text-shadow:none; filter:drop-shadow(0 0 9px rgba(255,47,180,.95)) drop-shadow(0 0 16px rgba(25,230,255,.6)) drop-shadow(0 2px 2px #000); }
.hero p { font-size:15px; font-weight:800; }
.last-updated { margin-top:0; padding:4px 14px 0; } .last-updated .lu-stamp { padding:7px 26px; }
.last-updated .lu-note { font-size:9.5px; margin-top:7px; color:#fff; font-weight:700; text-shadow:0 0 3px #000,0 0 6px #000,0 0 10px #000; }
.controls { padding:10px 16px 0; gap:9px; } #searchInput { padding-top:14px; padding-bottom:14px; }
.artists-link { width:max-content; margin:0 auto; font-size:12.5px; font-weight:700; color:#7df1ff; background:rgba(3,5,11,.82); border-radius:99px; padding:4px 14px; }
/* ジャンル・発売状況・エリア＝4つずつの小さなボタン。開いた中身はその段のすぐ下に横いっぱい */
.ni { width:15px; height:15px; flex:none; fill:none; stroke:currentColor; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }
.filter-label { font-size:15px; padding-left:28px; margin:0; } .filter-label::before { width:20px; height:16px; }
.filter-row { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); grid-auto-flow:row dense; gap:7px; } .filter-row .filter-label { grid-column:1/-1; }
.genre-groups, .genre-group, .genre-group.open, .genre-group.gg-single.open { display:contents; }
.filter-btn, .genre-group-toggle { width:100%; padding:9px 2px; font-size:13px; letter-spacing:0; text-align:center; background:rgba(8,24,38,.82); border:1px solid #2f6a86; border-radius:8px; display:flex; align-items:center; justify-content:center; gap:5px; }
.gg-count, .gg-arrow { display:none; }
.genre-group.open > .genre-group-toggle { border-color:#ff8ad6; }
.genre-group.open .genre-group-body { grid-column:1/-1; display:grid; grid-template-columns:repeat(auto-fill,minmax(98px,1fr)); gap:6px; margin:0; padding:8px; border:1px solid var(--p); border-radius:10px; background:rgba(3,5,11,.85); }
.genre-group-body .filter-btn { font-size:12px; padding:8px 2px; }
/* 記事＝写真と3行 */
body .pickup { margin-top:16px; } body .pickup .pk-sub { display:none; } body .pickup .pk-label { margin-bottom:0; padding-top:9px; padding-bottom:9px; font-size:17px; }
body .pickup a.pk-item { min-height:0; padding:12px 26px 12px 132px; border-color:#16303f; } body .pickup a.pk-item::before { width:120px; height:68px; top:12px; background-image:url(../img/neon_lights2.webp); background-position:0 30%; } body .pickup a.pk-item::after { top:38px; width:12px; height:12px; }
body .pickup a.pk-item:nth-of-type(3n+2)::before { background-position:100% 30%; }
body .pickup .pk-i-name, body .pickup .pk-i-line { white-space:nowrap; overflow:hidden; text-overflow:ellipsis; } body .pickup .pk-i-name { font-size:16.5px; margin-bottom:2px; } body .pickup .pk-i-line { font-size:12.5px; line-height:1.6; } body .pickup .pk-i-line:nth-of-type(3) { display:none; }
body .pickup .pk-more { padding:9px; font-size:13px; margin-top:12px; border-width:1.5px; }
/* カード＝二重に光る枠・上の帯・大きめの写真 */
main { padding:14px 12px; } .event-list { gap:26px; }
.event-card, .event-card:hover { overflow:visible; clip-path:none; background:none; box-shadow:none; padding:20px 10px 16px; border:1px solid transparent; border-radius:0; border-image:FRAME1 40 fill/40px/10px stretch; transform:none; }
.event-card { --k2:var(--c); } .event-card:nth-child(3n+2) { --k2:var(--g); border-image-source:FRAME2; } .event-card:nth-child(3n) { --k2:var(--p); border-image-source:FRAME3; }
.event-card::before { display:block; content:''; left:11px; right:auto; top:1px; bottom:auto; width:190px; height:14px; background:linear-gradient(90deg,var(--p) 0 156px,var(--c) 156px); clip-path:polygon(14px 0,156px 0,142px 100%,0 100%,14px 0,172px 0,190px 0,176px 100%,158px 100%,172px 0); }
.event-card::after { content:''; position:absolute; inset:-2px; pointer-events:none; background:linear-gradient(var(--k2),var(--k2)) 0 52%/5px 16%,linear-gradient(var(--k2),var(--k2)) 100% 22%/5px 14%,linear-gradient(var(--k2),var(--k2)) calc(100% - 28px) 100%/94px 5px; background-repeat:no-repeat; }
.event-card > * { position:relative; z-index:1; }
.card-body { padding:12px 14px 0 150px; min-height:112px; } .card-body::before { left:12px; top:12px; width:126px; height:98px; border-radius:6px; border-color:var(--k2); }
.genre-tag { display:none; } .event-artist { font-size:12px; margin-bottom:2px; letter-spacing:0; } .event-name, .event-name.solo { font-size:18.5px; line-height:1.32; margin-bottom:6px; }
.event-info { min-width:0; overflow-wrap:anywhere; } .event-concert-date { font-size:13.5px; font-weight:700; margin-bottom:4px; } .event-concert-date .ni { width:16px; height:16px; vertical-align:-3px; margin-right:5px; color:var(--k1); } .event-meta-item { font-size:11.5px; }
.article-btn { background:none; color:var(--g); border:1px solid var(--g); font-size:11.5px; padding:3px 10px; margin:0 0 4px; }
/* 受付＝細い1段（左に名前・右に日にちと印） */
.ticket-section { display:block; padding:10px 12px 4px; margin-top:4px; }
.ticket-item, .ticket-item[class*="status-"] { display:grid; grid-template-columns:minmax(0,1fr) auto; column-gap:8px; row-gap:1px; padding:8px 4px; background:none; border:0; border-top:1px solid #1b3a4c; border-radius:0; align-items:center; }
.ticket-section .ticket-item:first-child { border-top-color:var(--p); }
.ticket-item > * { grid-column:2; justify-self:end; } .ticket-item > .ticket-type { grid-column:1; grid-row:1/span 3; justify-self:start; font-size:12.5px; }
.ticket-date { font-size:17px; margin:0; text-align:right; } .ticket-date-soldout-note { font-size:12px; } .ticket-countdown { font-size:10.5px; } .ticket-countdown.today { font-size:12px; padding:3px 9px; } .show-date { font-size:1.08em; color:#fff; }
.ticket-item > .ticket-halves { grid-column:1/-1; grid-row:4; justify-self:stretch; margin:6px 0 0; border:1px solid #2f6a86; border-radius:8px; } .ticket-half { padding:7px 4px; font-size:15px; }
/* 並び＝12/30 すちこ「ピンクの文字が絵の横・白い文字は絵の下に統一」。携帯だけ。長い出演者は絵の下まで回りこむ・出演者と公演名が同じカードはその名前をピンクで横に */
@media (max-width:440px) { .event-info > .event-name, .event-info > .event-name.solo ~ .event-concert-date, .event-info > .event-name.solo ~ .article-btn { clear:both; }
  .event-info > .event-artist, .event-info > .event-name.solo { clear:none; color:#ff8ad6; font-size:14px; line-height:1.4; font-weight:800; margin-bottom:0; } .event-info > .event-name.solo { font-size:16.5px; }
  .event-info > .event-artist:not(.ev-long), .event-info > .event-name.solo:not(.ev-long) { display:flex; align-items:center; min-height:88px; } .longrun-badge + .event-artist:not(.ev-long), .longrun-badge + .event-name.solo:not(.ev-long) { min-height:58px; }
  .event-info > .event-artist.ev-long { font-size:12.5px; } .event-info > .event-name:not(.solo) { padding-top:6px; } .event-info > .article-btn { display:table; } }
/* 並びおわり */
/* 箱＝12/30 21時 すちこ「どこをポチれば飛べるか分かりにくい・囲った方がいい」。色は発売の状態・押して飛べる箱だけ右に ＞ ・押すと沈む */
.ticket-section { display:grid; grid-template-columns:minmax(0,1fr); gap:9px; }
.ticket-item, .ticket-item[class*="status-"], .ticket-section .ticket-item:first-child { --q:#3b5566; border:1.5px solid var(--q); border-radius:11px; padding:10px 12px; }
.ticket-item.status-urgent[class] { --q:var(--p); } .ticket-item.status-soon[class] { --q:var(--orange); } .ticket-item.status-normal[class] { --q:var(--c); } .ticket-item.status-selling[class] { --q:var(--g); }
.ticket-section a.ticket-item-link[class] { padding-right:30px; background:#0a1b2a; transition:transform .06s ease; -webkit-tap-highlight-color:transparent; } a.ticket-item-link:not(.soldout) { box-shadow:0 0 10px -2px var(--q),inset 0 1px 0 rgba(255,255,255,.12); }
a.ticket-item-link::after { content:""; position:absolute; right:13px; top:50%; width:8px; height:8px; margin-top:-5px; border:solid var(--q); border-width:3px 3px 0 0; transform:rotate(45deg); }
.ticket-section a.ticket-item-link[class]:hover { background:#10293d; } a.ticket-item-link:active, .ticket-half:active { transform:translateY(3px); }
.ticket-item > .ticket-halves { border:0; gap:8px; margin-top:8px; } .ticket-half, .ticket-half + .ticket-half { border:1.5px solid currentColor; border-radius:9px; background:#0a1b2a; }
@media (max-width:440px) { .ticket-section .ticket-item[class] { display:flex; flex-flow:row wrap; align-items:center; gap:5px 10px; } .ticket-section .ticket-item > .ticket-type, .ticket-section .ticket-item > .ticket-halves { flex:1 1 100%; margin-left:0; margin-right:0; } .ticket-section .ticket-item > .ticket-date { padding-left:12px; text-align:left; font-size:17px; } }
@media (max-width:374px) { .ticket-section .ticket-item[class] { gap:5px 7px; } .ticket-section .ticket-countdown { font-size:9.5px; letter-spacing:0; padding-left:5px; padding-right:5px; } }
/* 箱おわり */
/* ボタン＝全部ネオン。ホテルがいちばん上で大きい・売り場はいちばん下・押すと沈む */
.hotel-wide { margin:8px 12px 2px; } .card-footer { display:block; padding:6px 12px 6px; } .ticket-price { display:none; } .ticket-links { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:9px; } .ticket-links > span { grid-column:1/-1; }
/* 12/30 夜 すちこ「うちわのボタンがしょぼくて浮いてる・チケット売り場より大事・CD や Amazon Music も目立たせないと」＝お金になるボタンは全部ホテルと同じ大きさ・同じ塗り（色だけ違う）、売り場は線だけ */
.nb, .ticket-link-btn.nb { --t:#ff7fd3; --b:#ff1f9c; --s:255,47,180; display:flex; align-items:center; justify-content:center; gap:9px; max-width:none; min-height:56px; box-sizing:border-box; border-radius:99px; padding:9px 12px; font-size:16.5px; line-height:1.3; letter-spacing:0; font-weight:900; text-align:center; text-decoration:none; white-space:normal; color:#1a0210; background:linear-gradient(180deg,var(--t),var(--b)); border:2px solid rgba(255,255,255,.75); box-shadow:0 0 18px rgba(var(--s),.8),inset 0 1.5px 0 rgba(255,255,255,.75); transition:transform .06s ease; -webkit-tap-highlight-color:transparent; }
.nb .ni { width:28px; height:28px; } .nb.nb-full { grid-column:1/-1; }
.nb.nb-cd, .ticket-link-btn.nb.nb-cd { --t:#8ff5ff; --b:#14cdf0; --s:25,230,255; color:#00161c; }
.nb.nb-mu, .ticket-link-btn.nb.nb-mu { --t:#ffe98a; --b:#ffbe1a; --s:255,196,40; color:#1c1200; } .nb-mu span { word-break:keep-all; } @media (min-width:441px) { .nb.nb-mu, .ticket-link-btn.nb.nb-mu { font-size:15px; white-space:nowrap; } }
.nb.nb-hot, .ticket-link-btn.nb.nb-hot { --t:#8dff6a; --b:#38f01e; --s:77,255,46; color:#031006; grid-column:1/-1; } .nb-hot .hw-1, .nb-hot .hw-2 { display:block; } .nb-hot .hw-1 { font-size:11.5px; font-weight:800; }
.nb:hover, .ticket-link-btn.nb:hover { opacity:1; transform:none; } .nb:active, .ticket-link-btn.nb:active { transform:translateY(3px); }
.ticket-link-btn.neon-go { grid-column:1/-1; max-width:none; padding:10px; font-size:15px; text-shadow:none; color:#d9f6ff; background:linear-gradient(#071420,#071420) padding-box,linear-gradient(90deg,var(--p),var(--c)) border-box; border:1.8px solid transparent; box-shadow:none; }
footer a { color:#7df1ff; }
/* 下の固定バナー＝白い帯をやめて黒＋ネオンの線（12/30 すちこ「白いところ どうにかならない？」）。バナーの絵そのものは売り手の物なので変えない */
.fixed-banner { background:rgba(3,5,11,.92); border-top:2px solid transparent; border-image:linear-gradient(90deg,var(--p),var(--c) 50%,var(--g)) 1; box-shadow:0 -4px 16px rgba(25,230,255,.3); } .fixed-banner-close { background:#08283a; border:1px solid var(--c); }
@media (max-width:440px) { body::before { background-position:0 0,0 0,52% -40px; } .hero h1 { font-size:33px; } .hero p { font-size:13px; } .filter-btn, .genre-group-toggle { font-size:12px; gap:3px; }
  .card-body { display:flow-root; padding:10px 8px 0; min-height:0; } .card-body::before { position:static; float:left; width:98px; height:84px; margin:2px 12px 6px 0; } .event-info, .event-concert-date, .event-meta, .event-meta-item { display:block; } .ticket-section:empty { display:none; } .event-name, .event-name.solo { font-size:16.5px; } .ticket-section { padding-left:8px; padding-right:8px; } .ticket-date { font-size:15px; } .hotel-wide { margin-left:8px; margin-right:8px; } .card-footer { padding-left:8px; padding-right:8px; } .nb, .ticket-link-btn.nb { font-size:14.5px; padding:8px 9px; gap:7px; } .nb .ni { width:24px; height:24px; } .ticket-link-btn.neon-go { font-size:14.5px; }
  body .pickup a.pk-item { padding-left:108px; } body .pickup a.pk-item::before { width:96px; height:84px; background-position:0 6%; } body .pickup a.pk-item:nth-of-type(3n+2)::before { background-position:100% 6%; } body .pickup a.pk-item:nth-of-type(3n)::before { background-position:0 100%; } body .pickup a.pk-item::after { top:46px; } body .pickup .pk-i-line:last-child { white-space:normal; } body .pickup .pk-i-line:last-child b { display:block; } }
/* 12/30 夜：細い携帯で上の帯の字が折れる・上へボタンがバナーの × に重なる のを直した（バナーを閉じたら元の高さ） */
nav a { white-space:nowrap; } @media (max-width:374px) { header { padding:0 8px; } .logo { font-size:12px; letter-spacing:0; } nav { gap:8px; } nav a { font-size:10px; } }
@media (max-width:720px) { .fixed-banner:not([style*=none]) ~ #pagetop { bottom:150px; right:14px; } }
@media (min-width:701px) { body::before { background-size:auto,auto,cover; background-position:0 0,0 0,center 7%; } .hero { padding:96px 24px 20px; } .hero h1 { font-size:44px; } .last-updated .lu-note { font-size:12px; } .filter-row { grid-template-columns:repeat(8,minmax(0,1fr)); }
  .card-body { padding-left:176px; min-height:138px; } .card-body::before { width:150px; height:112px; } .event-name, .event-name.solo { font-size:21px; } .ticket-links, .hotel-wide { max-width:600px; margin-left:auto; margin-right:auto; } }
'''
CSS = CSS.replace('FRAME1', frame(G, CY)).replace('FRAME2', frame(P, G)).replace('FRAME3', frame(CY, P))
io.open('css/neon_v2.css', 'w', encoding='utf-8', newline='\n').write(CSS)
n = io.open('css/neon.css', encoding='utf-8', newline='').read()
io.open('css/neon.css', 'w', encoding='utf-8', newline='').write(n.replace('neon_lights.webp', 'neon_lights2.webp'))

SYM = {'music': '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>', 'stage': '<path d="M4 4h16v6a8 8 0 0 1-16 0z"/><path d="M8.5 8h.01M15.500 8h.01M9 12.500c2 1.600 4 1.600 6 0"/>', 'ento': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4M8 22h8"/>', 'odekake': '<circle cx="12" cy="10" r="8"/><path d="M12 2v16M4 10h16M6.500 4.500l11 11M17.500 4.500l-11 11M8 22l4-12 4 12"/>', 'haishin': '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M10 8l5 3-5 3zM8 22h8"/>', 'other': '<path d="M12 2l10 5v10l-10 5L2 17V7z"/><path d="M2 7l10 5 10-5M12 12v10"/>',
       'cal': '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/>', 'bed': '<path d="M2 20V5M2 16h20v4M22 16v-4a3 3 0 0 0-3-3H9v7"/><circle cx="5.500" cy="11.500" r="1.500"/>', 'cd': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3"/><path d="M12 5a7 7 0 0 1 7 7"/>', 'head': '<path d="M3 18v-5a9 9 0 0 1 18 0v5"/><rect x="2" y="14" width="5" height="7" rx="2"/><rect x="17" y="14" width="5" height="7" rx="2"/>', 'fan': '<path d="M12 15c-6-3-9-6-7-10 2-3 6-2 7 1 1-3 5-4 7-1 2 4-1 7-7 10zM12 15v7"/>',
       'book': '<path d="M12 6c-3-2-6-2-10-1v14c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1zM12 6v14"/>', 'pen': '<path d="M4 20l1-5L16 4l4 4L9 19zM14 6l4 4"/>', 'opera': '<circle cx="6.500" cy="16" r="4.500"/><circle cx="17.500" cy="16" r="4.500"/><path d="M4 12l2-8h3v10M20 12l-2-8h-3v10M9 9h6"/>', 'bag': '<path d="M4 8h16l1 13H3zM8 8V6a4 4 0 0 1 8 0v2"/>'}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + ''.join(f'<symbol id="ni-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in SYM.items()) + '</svg>'
ico = lambda k: f'<svg class="ni" aria-hidden="true"><use href="#ni-{k}"/></svg>'

LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'neon_v2'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s)
    if 'neon_v2.css' in s:
        out = re.sub(r'neon_v2\.css\?v=\w+', 'neon_v2.css?v=' + VER, s); q = '/CD|セブンネット/.test(label) ? " nb-cd" : "")'; out = out.replace(q, q[:-3] + '/Music/.test(label) ? " nb-mu" : "")')
    else:
        s0, end, _ = C.locate(s); A, B = s[:s0], s[end:]; NL = '\r\n'
        def r(where, a, b):
            global A, B
            t = A if where == 'A' else B; assert t.count(a) == 1, (where, t.count(a), a)
            t = t.replace(a, b)
            if where == 'A': A = t
            else: B = t
        def any_r(a, b): r('A' if a in A else 'B', a, b)
        any_r('css/neon.css?v=1230b', 'css/neon.css?v=' + VER)
        m = re.search(r'<link rel="stylesheet" href="css/neon\.css[^\r\n]*', A); any_r(m.group(0), m.group(0) + NL + f'<link rel="stylesheet" href="css/neon_v2.css?v={VER}"><!-- 12/30 部品ごと作り直した分（すちこ「だいぶいい感じ 書き換えれる？」） -->')
        any_r('<body>' + NL, '<body>' + NL + SPRITE + NL)
        any_r('<p>チケット抽選先行・先行販売・一般販売日をまとめてチェック</p>', '<p>チケットの発売日・締切をまとめてチェック</p>')
        any_r('data-genre="new">✨ 新着</button>' + NL + '  </div>' + NL, 'data-genre="new">新着</button>' + NL)
        any_r('その他すべて</button>' + NL + '      </div>' + NL + '    </div>' + NL + '  </div>' + NL, 'その他すべて</button>' + NL + '      </div>' + NL + '    </div>' + NL + '  </div>' + NL + '  </div>' + NL)
        for g, e, n in (('music', '🎵', '音楽'), ('stage', '🎭', '舞台'), ('ento', '🎪', 'エンタメ'), ('odekake', '🏟', 'おでかけ'), ('haishin', '📺', '配信'), ('other', '📦', 'その他')):
            any_r(f' {e} {n} <span class="gg-count">' if g not in ('haishin', 'other') else f'{e} {n} <span class="gg-count">', f'{ico(g)}{n}<span class="gg-count">')
        for a, b in (('data-status="urgent">🔴 今週発売', 'data-status="urgent">今週発売'), ('data-status="soon">🟠 今月発売', 'data-status="soon">今月発売'), ('data-region="kaigai">🌏 海外', 'data-region="kaigai">海外'), ('data-region="zenkoku">🚌 全国ツアー', 'data-region="zenkoku">全国ツアー'), ('<span class="pk-label">📖 ピックアップ記事</span>', '<span class="pk-label">ピックアップ記事</span>')): any_r(a, b)
        any_r('<div class="event-concert-date">📅 ', '<div class="event-concert-date">' + ico('cal'))
        i = B.index('    const btnInner = (icon, label) =>'); j = B.index('    const HOTEL_EXPEDIA_BTN'); old = B[i:j]
        r('B', old, NL.join(['    // 🆕12/30 すちこ OK＝お金になるボタンも全部ネオンの字のボタン（絵は css/neon_v2.css・線の絵は <body> のすぐ下の <symbol>）。上の BTN_WIDE は「先に並べる物」の表として使う',
            '    const nbIcon = (l) => /ホテル/.test(l) ? "bed" : /Music/.test(l) ? "head" : /CD|セブンネット|DVD/.test(l) ? "cd" : /耳栓/.test(l) ? "head" : /オペラグラス/.test(l) ? "opera" : /ぬりえ/.test(l) ? "pen" : /書籍|絵本|著書/.test(l) ? "book" : /うちわ/.test(l) ? "fan" : "bag";',
            '    const nbSvg = (k) => `<svg class="ni" aria-hidden="true"><use href="#ni-${k}"/></svg>`;',
            '    const btnInner = (icon, label) => `${nbSvg(nbIcon(label))}<span>${label}</span>`;',
            '    const btnImgCls = (label) => " nb" + (/ホテル/.test(label) ? " nb-hot" : /CD|セブンネット/.test(label) ? " nb-cd" : /Music/.test(label) ? " nb-mu" : "") + (BTN_WIDE[label] ? " nb-w" : "");', '']))
        a = B.index('<a class="hotel-wide-btn hw-txt"'); b = B.index('</a></div>`', a); h = B[a:b]
        nh = h.replace('class="hotel-wide-btn hw-txt"', 'class="nb nb-hot"'); nh = re.sub(r'<img src="img/btn_hotel_wide_blank\.png"[^>]*><span class="hw-t">', '${nbSvg("bed")}<span>', nh); assert nh.count('nbSvg') == 1
        r('B', h, nh)
        k = B.index('      .sort((x, y) => (y.includes(" btn-wide")'); k2 = B.index('      .join("");', k); o2 = B[k:k2]
        r('B', o2, NL.join(['      .sort((x, y) => nbRank(y) - nbRank(x))', '      .map((x, i, L) => { const n = L.filter(b => nbRank(b) === 1 || nbRank(b) === 2); return n.length % 2 && x === n[n.length - 1] ? x.replace(" nb", " nb nb-full") : x; })   // 2つずつ並べて、余った1つは横いっぱい', '']))
        r('B', '    const linksHTML = linkDefs' + NL, '    const nbRank = (h) => h.includes(" nb-hot") ? 3 : h.includes(" neon-go") ? 0 : h.includes(" nb-w") ? 2 : 1;   // ホテル→よく押される物→ほか→売り場はいちばん下' + NL + '    const linksHTML = linkDefs' + NL)
        out = A + s[s0:end] + B
    assert C.load(out) == E and out.count('\n') == out.count('\r\n')
    f = io.open('index.html', 'w', encoding='utf-8', newline=''); f.write(out); f.close()
finally:
    os.remove(LK)
p = 'tools/pickup_list.py'; t = io.open(p, encoding='utf-8', newline='').read()
i = t.index('def list_page'); t = t[:i].replace('📖 ピックアップ記事', 'ピックアップ記事') + t[i:]
f = io.open(p, 'w', encoding='utf-8', newline=''); f.write(t); f.close()
print('入れた', len(E), os.path.getsize('css/neon_v2.css'), os.path.getsize('img/neon_street2.webp'), os.path.getsize('img/neon_lights2.webp'))
