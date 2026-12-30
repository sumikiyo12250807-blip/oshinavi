# 12/30 21時台 すちこ「ピンクの文字が絵の横に・白い文字は絵の下に統一した方がいい」（携帯の幅だけ）
import io, os, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8'); os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1230/design/'
sys.path.insert(0, 'tools'); import compact_events as C
# ① カードの部品：長い名前（40字より長い）に印 ev-long
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'row_fix'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    if 'ev-long' not in s:
        s0, end, _ = C.locate(s); E = C.load(s); B = s[end:]
        for a, b in (('`<div class="event-artist">${ev.artist}</div>`', '`<div class="event-artist${ev.artist.length > 40 ? \' ev-long\' : \'\'}"><span>${ev.artist}</span></div>`'),
                     ("' solo' : ''}\">${ev.name}</div>", "' solo' : ''}${(ev.name||'').length > 40 ? ' ev-long' : ''}\"><span>${ev.name}</span></div>")):
            assert B.count(a) == 1, (a, B.count(a)); B = B.replace(a, b)
        out = s[:end] + B; assert C.load(out) == E and out.count('\n') == out.count('\r\n')
        f = io.open('index.html', 'w', encoding='utf-8', newline=''); f.write(out); f.close()
finally: os.remove(LK)
# ② 見た目
p = D + 'apply_v2.py'; s = io.open(p, encoding='utf-8').read(); A, B, N = '/* 並び＝', '/* 並びおわり */\n', '/* 箱＝'
n = A + '''12/30 すちこ「ピンクの文字が絵の横・白い文字は絵の下に統一」。携帯だけ。長い出演者は絵の下まで回りこむ・出演者と公演名が同じカードはその名前をピンクで横に */
@media (max-width:440px) { .event-info > .event-name, .event-info > .event-name.solo ~ .event-concert-date, .event-info > .event-name.solo ~ .article-btn { clear:both; }
  .event-info > .event-artist, .event-info > .event-name.solo { clear:none; color:#ff8ad6; font-size:14px; line-height:1.4; font-weight:800; margin-bottom:0; } .event-info > .event-name.solo { font-size:16.5px; }
  .event-info > .event-artist:not(.ev-long), .event-info > .event-name.solo:not(.ev-long) { display:flex; align-items:center; min-height:88px; } .longrun-badge + .event-artist:not(.ev-long), .longrun-badge + .event-name.solo:not(.ev-long) { min-height:58px; }
  .event-info > .event-artist.ev-long { font-size:12.5px; } .event-info > .event-name:not(.solo) { padding-top:6px; } .event-info > .article-btn { display:table; } }
''' + B
if A in s: i = s.index(A); j = s.index(B) + len(B); s = s[:i] + n + s[j:]
else: assert s.count(N) == 1; s = s.replace(N, n + N)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
for a in ([p, sys.argv[1]], [D + 'shot_wrap.py']):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8'); print(r.stdout[-300:], r.stderr[-500:])
