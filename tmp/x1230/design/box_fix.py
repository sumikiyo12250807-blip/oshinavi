# 12/30 21時 すちこ「どこをポチれば飛べるか分かりにくい・前は囲ってあった・囲った方がいい」＝受付を1つずつ箱で囲む
import io, os, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8'); os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1230/design/'
p = D + 'apply_v2.py'; s = io.open(p, encoding='utf-8').read()   # 読む時に改行をそろえる
o = 'a.ticket-item-link:hover { box-shadow:none; background:rgba(25,230,255,.07); }\n'
A, B = '/* 箱＝', '/* 箱おわり */\n'
n = A + '''12/30 21時 すちこ「どこをポチれば飛べるか分かりにくい・囲った方がいい」。色は発売の状態・押して飛べる箱だけ右に ＞ ・押すと沈む */
.ticket-section { display:grid; grid-template-columns:minmax(0,1fr); gap:9px; }
.ticket-item, .ticket-item[class*="status-"], .ticket-section .ticket-item:first-child { --q:#3b5566; border:1.5px solid var(--q); border-radius:11px; padding:10px 12px; }
.ticket-item.status-urgent[class] { --q:var(--p); } .ticket-item.status-soon[class] { --q:var(--orange); } .ticket-item.status-normal[class] { --q:var(--c); } .ticket-item.status-selling[class] { --q:var(--g); }
.ticket-section a.ticket-item-link[class] { padding-right:30px; background:#0a1b2a; transition:transform .06s ease; -webkit-tap-highlight-color:transparent; } a.ticket-item-link:not(.soldout) { box-shadow:0 0 10px -2px var(--q),inset 0 1px 0 rgba(255,255,255,.12); }
a.ticket-item-link::after { content:""; position:absolute; right:13px; top:50%; width:8px; height:8px; margin-top:-5px; border:solid var(--q); border-width:3px 3px 0 0; transform:rotate(45deg); }
.ticket-section a.ticket-item-link[class]:hover { background:#10293d; } a.ticket-item-link:active, .ticket-half:active { transform:translateY(3px); }
.ticket-item > .ticket-halves { border:0; gap:8px; margin-top:8px; } .ticket-half, .ticket-half + .ticket-half { border:1.5px solid currentColor; border-radius:9px; background:#0a1b2a; }
@media (max-width:440px) { .ticket-section .ticket-item[class] { display:flex; flex-flow:row wrap; align-items:center; gap:5px 10px; } .ticket-section .ticket-item > .ticket-type, .ticket-section .ticket-item > .ticket-halves { flex:1 1 100%; margin-left:0; margin-right:0; } .ticket-section .ticket-item > .ticket-date { padding-left:12px; text-align:left; font-size:17px; } }
@media (max-width:374px) { .ticket-section .ticket-item[class] { gap:5px 7px; } .ticket-section .ticket-countdown { font-size:9.5px; letter-spacing:0; padding-left:5px; padding-right:5px; } }
''' + B
if A in s: i = s.index(A); j = s.index(B) + len(B); s = s[:i] + n + s[j:]
else: assert s.count(o) == 1; s = s.replace(o, n)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
q = D + 'shot_wrap.py'; t = io.open(q, encoding='utf-8').read(); k = "add(lambda e: e['id'] == 71665, 1)\n"
if 'SPLIT' not in t:
    t = t.replace(k, k + "add(lambda e: any('一般発売' in t['type'] and 'fany' in (t.get('url') or '') and not t.get('soldout') for t in T(e)) and any('pia.jp' in (t.get('url') or '') and '一般発売' in t['type'] and not t.get('soldout') for t in T(e)) and len(T(e)) < 5, 2)  # SPLIT\n", 1)
    io.open(q, 'w', encoding='utf-8').write(t)
for a in ([p, sys.argv[1]], [q]):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8'); print(r.stdout[-300:], r.stderr[-500:])
