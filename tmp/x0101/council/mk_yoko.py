# 友だちに送る・カレンダー を どの幅でも横2つに（1回だけ）＋いろいろな幅で写真を撮る道具 test_yoko.py
import io
p = 'js/oshi.js'; s = io.open(p, encoding='utf-8', newline='').read(); a = 'repeat(auto-fit,minmax(130px,1fr))'; assert s.count(a) == 1
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, 'repeat(2,minmax(0,1fr))'))
t = io.open('tmp/x0101/council/test_card.py', encoding='utf-8').read().replace('site2/', 'site5/').replace('cht2', 'cht5').replace('chp2', 'chp5').replace('card.png', 'yoko.png')
i = t.index('(async()=>'); j = t.index('}catch(e)')
t = t[:i] + '''(async()=>{try{localStorage.clear();await L('index.html?q='+encodeURIComponent('黒夢'));await W(2500);
for(const w of [300,320,344,360,375,390,402,430,700,1000]){f.style.width=w+'px';await W(300);const r=[...D().querySelectorAll('.os-card')].map(c=>{const b=[...c.querySelectorAll('.os-b')],q=b.map(x=>x.getBoundingClientRect());return [b.length<2||Math.abs(q[0].top-q[1].top)<1,b.every(x=>x.scrollWidth<=x.clientWidth+1),q.map(x=>Math.round(x.width)+'x'+Math.round(x.height)).join(' ')]});P(w+' 横並び '+r.every(x=>x[0])+' 字が収まる '+r.every(x=>x[1])+' はみ出し '+(D().documentElement.scrollWidth-w)+' '+r[0][2])}
''' + t[j:]
i = t.index("io.open(S + 'p.html'"); j = t.index('srv.shutdown()')
t = t[:i] + '''io.open(S + 'p.html', 'w', encoding='utf-8').write(\'\'\'<body style="margin:0;display:flex;gap:10px;background:gray"><iframe id="a" src="index.html?q=%E9%BB%92%E5%A4%A2" style="border:0;width:320px;height:690px"></iframe><iframe id="b" src="index.html?q=%E6%B0%B4%E8%B0%B7%E8%B1%8A" style="border:0;width:390px;height:690px"></iframe><script>setTimeout(()=>{for(const i of ['a','b']){const d=document.getElementById(i).contentDocument;d.querySelector('.os-my').scrollIntoView({block:'start'});d.defaultView.scrollBy(0,-130)}},9000)</script>\'\'\')
subprocess.run(base + [f'--user-data-dir={S}../chp5', '--window-size=720,690', '--force-device-scale-factor=2', f'--screenshot={S}../yoko.png', U + 'p.html'], timeout=60, capture_output=True)
''' + t[j:]
io.open('tmp/x0101/council/test_yoko.py', 'w', encoding='utf-8').write(t)
