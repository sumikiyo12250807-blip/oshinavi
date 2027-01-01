# マイ推しの部品を 写し（tmp の中だけ）で動かして確かめる：手元の小さなサーバー＋ヘッドレスのブラウザー
import sys, os, re, io, shutil, threading, subprocess, functools, http.server, html
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
S = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/site/'
shutil.rmtree(S, ignore_errors=True)
for d in ('artist', 'js', 'img'): os.makedirs(S + d)
shutil.copy('js/oshi.js', S + 'js/oshi.js')
for f in ('btn_oshinavi_see.png', 'btn_cd_0915.png', 'btn2_uchiwa.png'): shutil.copy('img/' + f, S + 'img/' + f)
TAG = '<script src="../js/oshi.js" defer></script>'
for n in ('36386', '50', '31045'):
    h = io.open(f'artist/{n}.html', encoding='utf-8').read(); h = h.replace(B.GTAG, ''); assert 'googletagmanager' not in h
    io.open(f'{S}artist/{n}.html', 'w', encoding='utf-8').write(h.replace('</body>', TAG + '</body>'))
MY = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="robots" content="noindex,follow">
<title>マイ推し | OSHINAVI</title>__GTAG__<style>{B.CSS}.ev .n{{font-size:18px}}.ev .pre{{white-space:pre-line;margin:6px 0 10px}}</style></head><body>
<p class="note"><a href="index.html">OSHINAVI</a> ＞ マイ推し</p>
<h1>♥ マイ推し</h1>
<p class="note">会員登録なしで使えます。名前はこの携帯の中だけに残るので、しばらく来ないと消えることがあります。</p>
<p id="my-empty" hidden>まだ入っていません。<a href="artists.html">アーティスト一覧</a>から名前を開いて、「マイ推しに入れる」を押してください。</p>
<div id="my-list"></div>
<div class="os-bar"><button type="button" class="os-b g" id="my-send" hidden>マイ推しを自分に送る</button></div>
<p class="note">発売日や締切は変わることがあります。買う前に売り場のページで必ず確かめてください。</p>
<p class="note"><a href="artists.html">アーティスト一覧</a>｜<a href="index.html">OSHINAVI トップ</a></p>
<script src="js/oshi.js" defer></script></body></html>
'''
io.open('tmp/x0101/council/my_page.html', 'w', encoding='utf-8').write(MY)
io.open(S + 'my.html', 'w', encoding='utf-8').write(io.open('my.html', encoding='utf-8').read().replace(B.GTAG, ''))
# 1枚の中で 名前のページ→押す→マイ推し→リンクで戻す を順に動かし、結果を文字で出す
io.open(S + 't.html', 'w', encoding='utf-8').write('''<meta charset="utf-8"><pre id="o"></pre><iframe id="f" style="width:390px;height:800px"></iframe><script>
const o=document.getElementById('o'),f=document.getElementById('f'),W=m=>new Promise(r=>setTimeout(r,m)),P=s=>o.textContent+=s+'\\n',L=u=>new Promise(r=>{f.onload=()=>setTimeout(r,500);f.src=u}),Q=s=>f.contentDocument.querySelector(s),T=()=>[...f.contentDocument.querySelectorAll('#my-list .ev')].map(e=>e.innerText.replace(/\\n/g,' / ')).join(' || ');
(async()=>{try{localStorage.clear();await L('my.html');P('空 '+!Q('#my-empty').hidden+' 送る隠れ '+Q('#my-send').hidden);
await L('artist/36386.html');P('ボタン '+[...f.contentDocument.querySelectorAll('.os-bar>*')].map(e=>e.textContent+(e.hidden?'(隠)':'')));Q('.os-b').click();P('押した '+Q('.os-b').textContent);P('幅 '+f.contentDocument.documentElement.scrollWidth);
await L('artist/36386.html');P('開き直し '+Q('.os-b').textContent);Q('.os-b.g').click();P('送る文 '+Q('.os-m').textContent.replace(/\\n/g,' / '));P('LINE '+decodeURIComponent(Q('.os-d a').href).slice(0,60));
await L('artist/50.html');Q('.os-b').click();await L('my.html');await W(500);P('一覧 '+T());Q('#my-send').click();P('自分に '+Q('.os-m').textContent.replace(/\\n/g,' / '));
localStorage.clear();await L('my.html?my=50-36386-31045-abc-999999');await W(500);P('戻した '+T());P('保存 '+localStorage.oshi_my);P('行き先 '+f.contentWindow.location.search);
[...f.contentDocument.querySelectorAll('#my-list .os-b')][0].click();P('はずした残り '+JSON.parse(localStorage.oshi_my).length)}catch(e){P('ERR '+e)}document.title='done'})()
</script>''')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{srv.server_port}/'
C = next(c for c in ('C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe') if os.path.exists(c))
base = [C, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=15000']
r = subprocess.run(base + [f'--user-data-dir={S}../cht', '--dump-dom', U + 't.html'], timeout=60, capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout, re.S); print(html.unescape(m[1]) if m else r.stdout[-500:] + r.stderr[-500:])
io.open(S + 'p.html', 'w', encoding='utf-8').write('<body style="margin:0;display:flex;gap:10px;background:gray"><iframe src="artist/36386.html" style="border:0;width:390px;height:900px"></iframe><iframe src="my.html?my=50-36386-31045" style="border:0;width:390px;height:900px"></iframe>')
subprocess.run(base + [f'--user-data-dir={S}../chp', '--window-size=800,900', f'--screenshot={S}../oshi.png', U + 'p.html'], timeout=60, capture_output=True)
srv.shutdown()
