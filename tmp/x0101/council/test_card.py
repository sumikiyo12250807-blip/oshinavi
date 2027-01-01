# トップのカードのボタンを 写し（公開用に分けた形）で動かして確かめる
import sys, os, re, io, shutil, threading, subprocess, functools, http.server, html
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B, publish_split as P
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/site2/'
shutil.rmtree(S, ignore_errors=True)
for d in ('artist', 'js', 'ev'): os.makedirs(S + d)
for d in ('css', 'img'): shutil.copytree(d, S + d, ignore=shutil.ignore_patterns('*.mp4'))
for f in ('js/oshi.js', 'js/ev_artists.json'): shutil.copy(f, S + f)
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
(async()=>{try{localStorage.clear();await L('index.html');const cs=[...D().querySelectorAll('.event-card')];P('カード '+cs.length+' ボタンの帯 '+D().querySelectorAll('.os-card').length+' 幅 '+D().documentElement.scrollWidth);
await W(3000);P('推しボタンが隠れたカード '+D().querySelectorAll('.os-card .os-b[hidden]').length+'/24');P('ボタン '+[...cs[0].querySelectorAll('.os-b')].map(e=>e.textContent));
for(const q of ['水谷豊','黒夢','空を横切る','モーツァルト!','RUFFHOUSE']){await L('index.html?q='+encodeURIComponent(q));await W(2500);const c=Q('.event-card');if(!c){P(q+' カードなし');continue}const b=c.querySelectorAll('.os-b');P('## '+q+' id'+c.dataset.id+' '+[...b].map(e=>e.textContent));
b[0].click();await W(1200);P(' 推し→ '+b[0].textContent+' / '+txt(Q('dialog')).slice(0,200));shut();await W(50);b[1].click();await W(600);P(' 送る→ '+txt(Q('.os-m')));shut();await W(50);if(b[2]){b[2].click();await W(200);P(' 暦→ '+[...D().querySelectorAll('dialog .os-m')].slice(0,3).map(txt).join(' || ')+' '+D().querySelectorAll('dialog .os-m').length+'枠');const g=Q('dialog a');P('  '+decodeURIComponent(g.href).slice(50,330).replace(/\\n/g,' / '));P('  ics '+(await (await fetch(D().querySelectorAll('dialog a')[1].href)).text()).replace(/\\r\\n/g,' ; ').slice(0,420));shut()}}
P('保存 '+localStorage.oshi_my);await L('index.html?q='+encodeURIComponent('水谷豊'));await W(2500);P('開き直し '+Q('.os-b').textContent);await L('my.html');await W(800);P('一覧 '+[...D().querySelectorAll('#my-list .ev')].map(txt).join(' || '));
}catch(e){P('ERR '+e+e.stack)}document.title='done'})()
</script>''')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{srv.server_port}/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
base = [C, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=60000']
r = subprocess.run(base + [f'--user-data-dir={S}../cht2', '--dump-dom', U + 't.html'], timeout=100, capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout, re.S); print(html.unescape(m[1]) if m else r.stdout[-500:] + r.stderr[-500:])
io.open(S + 'p.html', 'w', encoding='utf-8').write('''<body style="margin:0;display:flex;gap:10px;background:gray"><iframe id="a" src="index.html?q=%E9%BB%92%E5%A4%A2" style="border:0;width:390px;height:900px"></iframe><iframe id="b" src="index.html?q=%E6%B0%B4%E8%B0%B7%E8%B1%8A" style="border:0;width:390px;height:900px"></iframe><script>setTimeout(()=>{for(const i of ['a','b']){const d=document.getElementById(i).contentDocument,c=d.querySelector('.os-card');c.scrollIntoView({block:'center'});if(i=='b')c.querySelector('.os-b.c').click()}},9000)</script>''')
subprocess.run(base + [f'--user-data-dir={S}../chp2', '--window-size=800,900', f'--screenshot={S}../card.png', U + 'p.html'], timeout=60, capture_output=True)
srv.shutdown()
