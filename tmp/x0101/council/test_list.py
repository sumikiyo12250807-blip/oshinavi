# アーティスト一覧の50音の板を 写しで押して確かめる
import sys, os, re, io, shutil, threading, subprocess, functools, http.server, html
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/site3/'
shutil.rmtree(S, ignore_errors=True); os.makedirs(S + 'img'); shutil.copy('img/neon_street2.webp', S + 'img/')
io.open(S + 'artists.html', 'w', encoding='utf-8').write(io.open('artists.html', encoding='utf-8').read().replace(B.GTAG, ''))
io.open(S + 't.html', 'w', encoding='utf-8').write('''<meta charset="utf-8"><pre id="o"></pre><iframe id="f" src="artists.html" style="width:390px;height:800px"></iframe><script>
const o=document.getElementById('o'),f=document.getElementById('f'),P=s=>o.textContent+=s+'\\n',Q=s=>f.contentDocument.querySelector(s),N=()=>[...f.contentDocument.querySelectorAll('#list section:not([hidden]) li:not([hidden]) a')].map(a=>a.textContent),ev=(b,t,x,y)=>b.dispatchEvent(new f.contentWindow.PointerEvent(t,{bubbles:true,cancelable:true,pointerId:1,clientX:x,clientY:y})),press=(b,dx,dy)=>{ev(b,'pointerdown',100,100);ev(b,'pointermove',100+dx,100+dy);ev(b,'pointerup',100+dx,100+dy)},
R=['あいうえお','かきくけこ','さしすせそ','たちつてと','なにぬねの','はひふへほ','まみむめも','や ゆ よ','らりるれろ','わをんー '],DX=[0,-40,0,40,0],DY=[0,0,-40,0,40],B=k=>Q('#pad [data-k="'+k+'"]'),
flick=c=>{const k=R.findIndex(r=>r.includes(c)),d=R[k].indexOf(c);press(B(k),DX[d],DY[d])},multi=c=>{const k=R.findIndex(r=>r.includes(c)),n=R[k].replace(/ /g,'').indexOf(c);press(Q('#nx'),0,0);for(let i=0;i<=n;i++)press(B(k),0,0)},F=i=>press(Q('#'+i),0,0);
f.onload=()=>{try{P('はじめ '+N().length+'組 幅 '+f.contentDocument.documentElement.scrollWidth+' 貼りつき '+[...f.contentDocument.querySelectorAll('*')].filter(e=>getComputedStyle(e).position==='sticky').length);
for(const [n,h] of [['フリック',flick],['続けて押す',multi]])for(const w of ['みす','みすたに','くろゆめ','ひす']){F('cl');for(const c of w)h(c);P(n+' '+w+' → 窓「'+Q('#q').value+'」 '+Q('#hit').textContent+' / '+N().slice(0,5).join('、'))}
F('cl');flick('は');F('dk');P('は゛ → '+Q('#q').value);F('dk');P('もう1回 → '+Q('#q').value);F('bs');P('1文字消す → 「'+Q('#q').value+'」');F('sw');press(B(1),0,0);press(Q('#nx'),0,0);for(let i=0;i<4;i++)press(B(6),0,0);P('ABC a,s → 「'+Q('#q').value+'」 '+Q('#hit').textContent+' / '+N().slice(0,5).join('、'));F('sw');F('cl');press(B(8),0,0);P('123 9 → 「'+Q('#q').value+'」 '+N().slice(0,4).join('、'));
Q('#q').value='水谷';Q('#q').dispatchEvent(new Event('input'));P('打った 水谷 → '+Q('#hit').textContent+' / '+N().join('、'));F('cl');P('全部消す → '+N().length)}catch(e){P('ERR '+e)}}
</script>''')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{srv.server_port}/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
base = [C, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-dark-mode', '--virtual-time-budget=12000']
r = subprocess.run(base + [f'--user-data-dir={S}../cht3', '--dump-dom', U + 't.html'], timeout=60, capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout, re.S); print(html.unescape(m[1]) if m else r.stderr[-500:])
io.open(S + 'p.html', 'w', encoding='utf-8').write('''<meta charset="utf-8"><body style="margin:0;display:flex;gap:10px;background:gray"><iframe src="artists.html" style="border:0;width:390px;height:900px"></iframe><iframe id="b" src="artists.html" style="border:0;width:390px;height:900px"></iframe><script>setTimeout(()=>{const d=document.getElementById('b').contentDocument;const w=document.getElementById('b').contentWindow,q=d.getElementById('q');q.value='みす';q.dispatchEvent(new w.Event('input'));const b=d.querySelector('#pad [data-k="3"]');b.dispatchEvent(new w.PointerEvent('pointerdown',{bubbles:true,pointerId:1,clientX:50,clientY:50}));b.dispatchEvent(new w.PointerEvent('pointermove',{bubbles:true,pointerId:1,clientX:10,clientY:50}))},4000)</script>''')
subprocess.run(base + [f'--user-data-dir={S}../chp3', '--window-size=800,900', f'--screenshot={S}../list.png', U + 'p.html'], timeout=60, capture_output=True)
srv.shutdown()
