# トップのカードのボタンを 写し（公開用に分けた形）で動かして確かめる
import sys, os, re, io, shutil, threading, subprocess, functools, http.server, html
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B, publish_split as P
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/site4/'
shutil.rmtree(S, ignore_errors=True)
for d in ('artist', 'js', 'ev'): os.makedirs(S + d)
for d in ('css', 'img'): shutil.copytree(d, S + d, ignore=shutil.ignore_patterns('*.mp4'))
for f in ('js/oshi.js', 'js/ev_artists.json', 'js/find.js'): shutil.copy(f, S + f)
src = io.open('index.html', encoding='utf-8', newline='').read(); TAG = '<script src="js/oshi.js" defer></script>'
if TAG not in src: src = src.replace('\n</body>', '\n' + TAG + '\n</body>')
assert src.count(TAG) == 1
out, files, n = P.split(src)
for f, b in files.items(): io.open(S + f, 'w', encoding='utf-8').write(b)
out = re.sub(r'<script[^>]+src="https?://[^>]+></script>', '', out); out = re.sub(r'<(?:img|iframe)[^>]+src="https?://[^>]+>', '', out)
io.open(S + 'index.html', 'w', encoding='utf-8').write(out)
for x in ('50', '36386'): io.open(f'{S}artist/{x}.html', 'w', encoding='utf-8').write(io.open(f'artist/{x}.html', encoding='utf-8').read().replace(B.GTAG, ''))
io.open(S + 'my.html', 'w', encoding='utf-8').write(io.open('my.html', encoding='utf-8').read().replace(B.GTAG, ''))
io.open(S + 't.html', 'w', encoding='utf-8').write('''<meta charset="utf-8"><pre id="o"></pre><iframe id="f" style="width:390px;height:800px"></iframe><script>
const o=document.getElementById('o'),f=document.getElementById('f'),W=m=>new Promise(r=>setTimeout(r,m)),P=s=>o.textContent+=s+'\\n',L=u=>new Promise(r=>{f.onload=()=>setTimeout(r,1500);f.src=u}),D=()=>f.contentDocument,Q=s=>D().querySelector(s),card=id=>Q('.event-card[data-id="'+id+'"]'),txt=e=>e?e.innerText.replace(/\\s+/g,' '):'なし',shut=()=>D().querySelectorAll('dialog').forEach(d=>d.remove());
(async()=>{try{localStorage.clear();await L('index.html');await W(3000);const q=Q('#searchInput'),type=async v=>{q.focus();q.value=v;q.dispatchEvent(new Event('input'));await W(300)},C=()=>[...D().querySelectorAll('.event-card')].map(c=>c.querySelector('.event-artist,.event-name').textContent.trim().slice(0,24)),S=()=>[...D().querySelectorAll('.suggest-item')].map(x=>x.textContent.slice(0,16)).slice(0,4).join('／');
await type('み');await W(3000);P('読んだ '+!!f.contentWindow.oshiFind);
for(const [v,w] of [['みるく','M!LK'],['みとりず','見取り図'],['mitorizu','見取り図'],['くろゆめ','黒夢'],['さんゆうていうたるた','歌る多'],['きりたに','切'],['はちみつ','蜂蜜'],['にしかわきよし','西川きよし'],['ばら',''],['ロック',''],['東京',''],['zzzzqq','']]){const t0=performance.now();await type(v);const r=C();P((w&&!r.some(x=>x.includes(w))&&!S().includes(w)?'× ':'')+v+' → '+Q('#resultCount').textContent+'件 '+r.slice(0,3).join('、')+' ［候補 '+S()+'］ '+Math.round(performance.now()-t0-300)+'ms')}
for(const v of ['M!LK','黒夢','みるく']){await L('index.html?q='+encodeURIComponent(v));await W(4000);P('リンクで '+v+' → '+Q('#resultCount').textContent+'件 '+C().slice(0,3).join('、'))}
}catch(e){P('ERR '+e+e.stack)}document.title='done'})()
</script>''')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{srv.server_port}/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
base = [C, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=60000']
r = subprocess.run(base + [f'--user-data-dir={S}../cht4', '--dump-dom', U + 't.html'], timeout=100, capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout, re.S); print(html.unescape(m[1]) if m else r.stdout[-500:] + r.stderr[-500:])
srv.shutdown()
