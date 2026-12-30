# サイバーパンクの見本4種類の色と絵を themes/ に書く（e ネオン街／f 黄色と黒／g 夕焼けの電脳／h 青い操縦席）
import os, random, urllib.parse
os.chdir('C:/Users/user/oshinavi/tmp/x1230/design/themes')
def uri(w, h, body): return 'url("data:image/svg+xml,' + urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (w, h, w, h, body)) + '")'
def city(seed):   # ビルの列（奥＝紫・手前＝濃紺＋光る窓）とネオンの看板
    r = random.Random(seed); o = ''; H = 250
    for col, lo, hi, win in (('#5a1f9e', 90, 190, None), ('#160a3d', 50, 150, ('#00f0ff', '#ff2bd6', '#ffe14a'))):
        x = -5
        while x < 505:
            w = r.randint(28, 58); h = r.randint(lo, hi); o += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, H - h, w, h, col)
            if win:
                for yy in range(H - h + 8, H - 6, 11):
                    for xx in range(x + 6, x + w - 6, 9):
                        if r.random() < .42: o += '<rect x="%d" y="%d" width="4" height="5" fill="%s"/>' % (xx, yy, r.choice(win))
            x += w + r.randint(0, 5)
    for x, y, t, c in ((22, 118, '推し活', '#ff2bd6'), (446, 104, 'ライブ', '#00f0ff')):
        o += '<rect x="%d" y="%d" width="30" height="%d" rx="3" fill="#12052e" stroke="%s" stroke-width="2.5"/>' % (x, y, 26 * len(t) + 8, c)
        for i, ch in enumerate(t):
            o += '<text x="%d" y="%d" font-size="21" font-weight="900" text-anchor="middle" font-family="Meiryo,sans-serif" fill="%s">%s</text>' % (x + 15, y + 25 + i * 26, c, '|' if ch == 'ー' else ch)
    return uri(500, H, o)
def sunset():     # しましまの太陽と、奥へのびる格子
    o = '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe14a"/><stop offset="1" stop-color="#ff2b8f"/></linearGradient><clipPath id="c"><rect width="500" height="180"/></clipPath></defs><g clip-path="url(#c)"><circle cx="250" cy="150" r="112" fill="url(#s)"/>'
    for i in range(6): o += '<rect x="130" y="%d" width="240" height="%d" fill="#8a1fb8"/>' % (98 + i * 14, 2 + i)
    o += '</g><rect y="180" width="500" height="90" fill="#2a0a5e"/><g stroke="#00f0ff" stroke-width="1.6">'
    for i in range(-14, 15): o += '<line x1="%d" y1="180" x2="%d" y2="270"/>' % (250 + i * 18, 250 + i * 75)
    for y in (180, 186, 195, 208, 226, 250): o += '<line x1="0" y1="%d" x2="500" y2="%d"/>' % (y, y)
    return uri(500, 270, o + '</g>')
BASE = '''
:root { --red:#ff6b81; --orange:#ffb84d; --green:#5dffb0; --show:#ffb02e; }
*, *::before, *::after { transition:none !important; animation:none !important; }
.logo { background:none; -webkit-text-fill-color:var(--logo); color:var(--logo); } .logo::before { display:none; }
header { background:var(--head); border-bottom:2px solid var(--line); } nav a { color:var(--navink); } nav a.active { color:var(--logo) !important; }
.hero { border-bottom:2px solid var(--line); }
.hero h1 { background:none; animation:none; font-size:29px; -webkit-text-fill-color:var(--heroink); color:var(--heroink); filter:none; text-shadow:var(--glow); }
.hero p { color:var(--heroink); }
.last-updated, .controls { background:transparent; border-bottom:0; } .last-updated .lu-stamp, .artists-link { color:var(--pageaccent); } .last-updated .lu-note, .filter-label, .result-meta { color:var(--pageink); } .result-meta span { color:var(--pageaccent); }
.search-wrap { max-width:none; } .search-wrap::before, .search-wrap::after { display:none; }
#searchInput { background:var(--bg2); border:2px solid var(--accent2); border-radius:0; box-shadow:var(--sglow); } #searchInput::placeholder { color:#cfd6ea; }
.pickup, .event-card { border:0; border-radius:0; background:linear-gradient(225deg,var(--line) 0 17px,transparent 17px),linear-gradient(45deg,var(--line) 0 17px,transparent 17px),var(--bg2); box-shadow:inset 0 0 0 2px var(--line); clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,22px 100%,0 calc(100% - 22px)); }
.pickup .pk-i-name { color:var(--accent); } .pickup .pk-i-line { text-decoration:none; }
.pickup .pk-more { background:var(--btn); border-color:var(--btn); color:var(--onbtn); border-radius:0; clip-path:polygon(0 0,calc(100% - 12px) 0,100% 12px,100% 100%,12px 100%,0 calc(100% - 12px)); }
.filter-btn, .genre-group-toggle { background:var(--chip); border:1.5px solid var(--chipline); color:var(--chipink); border-radius:0; box-shadow:none; backdrop-filter:none; } .filter-btn::before { display:none; } .gg-count { color:inherit; opacity:.8; }
.filter-btn.active, .genre-group:has(.filter-btn.active) > .genre-group-toggle { background:var(--btn); border-color:var(--btn); color:var(--onbtn); text-shadow:none; box-shadow:var(--bglow); }
.gg-arrow { color:var(--arrow); text-shadow:none; }
.event-card::before { width:6px; background:var(--side); } .event-card { padding-bottom:6px; }
.event-concert-date { border-radius:0; background:var(--datebg); color:var(--dateink); border-left:5px solid var(--dateline); }
.ticket-item { border-radius:0; border-width:1.5px; } .show-date { color:var(--show); }
.ticket-item.status-urgent { border-color:var(--red); } .ticket-item.status-soon { border-color:var(--orange); } .ticket-item.status-normal { border-color:var(--accent2); } .ticket-item.status-selling { border-color:var(--green); }
.genre-tag { border-radius:0; }
'''
open('_cyber.css', 'w', encoding='utf-8').write(BASE)
T = {}
T['e'] = ''':root { --accent:#ff5ce1; --accent2:#2ff3ff; --bg2:#1d0f4d; --bg3:#2a1866; --text:#fff; --text-muted:#c3b8ea; --border:#4a33a0;
 --logo:#2ff3ff; --head:#12052e; --navink:#d9cfff; --line:#ff2bd6; --heroink:#fff; --glow:0 0 4px #ff2bd6,0 0 16px #ff2bd6,0 0 34px #ff2bd6; --pageink:#d9cfff; --pageaccent:#2ff3ff;
 --btn:#ff2bd6; --onbtn:#1a0038; --chip:#2a1866; --chipline:#2ff3ff; --chipink:#fff; --arrow:#ff5ce1; --side:linear-gradient(#ff2bd6,#2ff3ff); --datebg:#0b4a78; --dateink:#8ff8ff; --dateline:#2ff3ff; --sglow:0 0 16px rgba(47,243,255,.75); --bglow:0 0 16px #ff2bd6; }
body { background:linear-gradient(180deg,#3a1191,#2b0f7a 900px,#1b1470); }
.hero { padding:34px 14px 178px; background:%s center bottom/500px 250px repeat-x,linear-gradient(180deg,#2b0a7a,#a21fc4 75%%,#ff4fa8); }''' % city(7)
T['f'] = ''':root { --accent:#ffe600; --accent2:#00e5ff; --bg2:#141414; --bg3:#232323; --text:#fff; --text-muted:#c4c4c4; --border:#4a4a4a;
 --logo:#ffe600; --head:#111; --navink:#eee; --line:#111; --heroink:#111; --glow:3px 0 0 #00e5ff,-2px 0 0 #ff2b5e; --pageink:#2b2700; --pageaccent:#111;
 --btn:#ff2b5e; --onbtn:#fff; --chip:#111; --chipline:#111; --chipink:#fff; --arrow:#ffe600; --side:repeating-linear-gradient(135deg,#ffe600 0 9px,#111 9px 18px); --datebg:#ffe600; --dateink:#111; --dateline:#ff2b5e; --sglow:none; --bglow:none; }
body { background:repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 1px,transparent 1px 5px),#ffe600; }
.hero { padding:40px 14px 58px; background:repeating-linear-gradient(135deg,#111 0 16px,#ffe600 16px 32px) left bottom/100% 20px no-repeat; } .hero h1 { font-size:31px; }
.event-card::before { width:10px; } .pickup .pk-sub { color:#00e5ff; }'''
T['g'] = ''':root { --accent:#ff8fd0; --accent2:#4df5ff; --bg2:#3a1280; --bg3:#4b1c9c; --text:#fff; --text-muted:#dcc8ff; --border:#7440c9;
 --logo:#ffe14a; --head:#3a0f7a; --navink:#f0dfff; --line:#4df5ff; --heroink:#fff; --glow:0 3px 0 #b0126f,0 0 18px rgba(80,0,120,.9); --pageink:#fff; --pageaccent:#ffe14a;
 --btn:#ffe14a; --onbtn:#3a0f5e; --chip:#5a1fa8; --chipline:#ff8fd0; --chipink:#fff; --arrow:#ffe14a; --side:linear-gradient(#ffe14a,#ff2b8f); --datebg:#ff2b8f; --dateink:#fff; --dateline:#ffe14a; --sglow:0 0 14px rgba(77,245,255,.7); --bglow:0 0 14px rgba(255,225,74,.8); }
body { background:linear-gradient(180deg,#7a1fc0,#b0269e 700px,#d43a86 1300px,#7a2bd0 2300px); }
.hero { padding:30px 14px 232px; background:%s center bottom/500px 270px repeat-x,linear-gradient(180deg,#5a17b0,#8a1fb8); }''' % sunset()
T['h'] = ''':root { --accent:#7dffea; --accent2:#8fe9ff; --bg2:#06327a; --bg3:#0a43a0; --text:#fff; --text-muted:#bcd9ff; --border:#2f74d6;
 --logo:#fff; --head:#0428a0; --navink:#d6e8ff; --line:#7df3ff; --heroink:#fff; --glow:0 0 12px #7df3ff; --pageink:#eaf6ff; --pageaccent:#fff;
 --btn:#ff3d8b; --onbtn:#fff; --chip:#0a43a0; --chipline:#7df3ff; --chipink:#fff; --arrow:#7dffea; --side:#ff3d8b; --datebg:#7df3ff; --dateink:#042a6e; --dateline:#ff3d8b; --sglow:0 0 14px rgba(125,243,255,.8); --bglow:0 0 14px rgba(255,61,139,.9); }
body { background:linear-gradient(rgba(255,255,255,.10) 1px,transparent 1px) 0 0/100% 26px,linear-gradient(90deg,rgba(255,255,255,.10) 1px,transparent 1px) 0 0/26px 100%,linear-gradient(180deg,#0b5cff,#0a8cff 1200px,#1f6bff); }
.hero { padding:50px 14px 46px; position:relative; background:radial-gradient(circle at 50% 50%,transparent 0 118px,rgba(125,243,255,.75) 119px 121px,transparent 122px 138px,rgba(125,243,255,.45) 139px 144px,transparent 145px); }'''
for k, v in T.items(): open(k + '.css', 'w', encoding='utf-8').write(v)
print({k: len(v) for k, v in T.items()})
