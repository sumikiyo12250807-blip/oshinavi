# 見本のページを作る：マイ推し・カレンダー・友だちに送る＋売り場ぜんぶの時刻順の表（サイトには出さない）
import sys, json, re, html, os
from datetime import date, datetime
sys.argv = ['x']; sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'tools'); sys.path.insert(0, 'tmp/x0101/council')
import pick_mock as P
VN = [('pia.jp', 'チケットぴあ'), ('eplus', 'e+'), ('fany', 'FANY'), ('tiget', 'TIGET'), ('ticketdive', 'TicketDive'), ('livepocket', 'livePocket'), ('zaiko', 'ZAIKO'), ('rakuten', '楽天チケット')]
def row(r):
    t = r['type']; m = re.match(r'^(.*)[（(]([^（）()]*)[）)]([^（）()]*)$', t); lab, perf, tail = m.groups() if m else (t, '', '')
    st = re.search(r'(\d{1,2}:\d{2})\s*(?:発売|受付|販売)', tail); en = re.search(r'〜\s*(?:R\d+年\s*)?\d{1,2}/\d{1,2}\s*(\d{1,2}:\d{2})', tail)
    st, en = st and st[1], en and en[1]; pre = r['st'] == '発売前'
    if pre and r['sd'] == '2027-01-01' and (not st or datetime.now().strftime('%H:%M') >= st.zfill(5)): pre = False
    end = None if r['unk'] or r['uso'] or r['d'] == r['sd'] else r['d']
    if not pre and not end: return None
    if end == '2027-01-01' : return None
    return {'k': '発売' if pre else '締切', 'd': r['sd'] if pre else end, 't': (st if pre else en) or '', 'e': end if pre else None, 'et': en if pre and end else '',
            'l': re.sub(r'^[●○]', '', lab).strip(), 'p': perf, 'n': r['name'], 'v': next((b for a, b in VN if a in r['u']), '売り場'), 'u': r['u'], 'pl': r['venue']}
D = []
for n in ('見取り図', 'きのホ。', 'sacra', 'サカナクション', '水谷豊', '桂文枝'):
    R = [x for x in map(row, P.pack(n)) if x]; R.sort(key=lambda x: (x['d'], x['t'].zfill(5) if x['t'] else '99', x['k'])); D.append({'n': n, 'num': P.reg[P.B.norm(n)], 'r': R}); print(n, len(R), sorted({x['v'] for x in R}), R[0]['d'], R[0]['t'], R[0]['l'][:30])
T = r'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>マイ推しの見本</title>
<meta name="claude:search" content="チケット情報サイトの新しい機能の見本。名前をマイ推しに入れる、発売や締切をカレンダーに足す、友だちに送る、の3つのボタンと、売り場ごとの受付を時刻順に並べた1枚の表。黒い背景にピンク・水色・緑のネオンの見た目。">
<style>
*{box-sizing:border-box;min-width:0}body{margin:0;color-scheme:dark;background:#04070f;color:#fff;font:16px/1.55 "Hiragino Sans","Noto Sans JP","Yu Gothic UI",Meiryo,sans-serif;--p:#ff2fb4;--c:#19e6ff;--g:#4dff2e;overflow-x:clip}
.w{max-width:720px;margin:0 auto;padding:0 14px}button,.b{font:inherit;color:#fff;cursor:pointer;text-decoration:none}:focus-visible{outline:3px solid #fff;outline-offset:2px}
.top{background:linear-gradient(115deg,#8d0f62,#123a63 55%,#115c1a);padding:18px 0 20px}h1{font-size:30px;line-height:1.15;margin:0;font-weight:900}.top p{margin:6px 0 0;font-size:14px}
nav{position:sticky;top:0;z-index:5;background:#04070f;border-bottom:2px solid var(--c);padding:10px 0}nav .w{display:grid;grid-template-columns:1fr 1fr;gap:8px}
nav button{min-height:48px;border-radius:99px;border:2px solid #3b7d9b;background:#0a1a28;font-weight:800;font-size:15px}nav [aria-pressed=true]{background:#d91391;border-color:#ff8ad6}
h2{font-size:22px;margin:24px 0 8px;font-weight:900}.my{border:2px solid var(--p);border-radius:14px;padding:14px;margin-top:18px;background:#1a0716}.my h2{margin:0 0 6px}.my p{margin:0;color:#ffd3ee}
.my ul{list-style:none;margin:8px 0 0;padding:0}.my li{display:flex;gap:10px;align-items:center;border-top:1px solid #6b1b4f;padding:10px 0}.my li>div{flex:1}.my b{font-size:17px}.my small{display:block;font-size:14px;color:#ffd3ee}
.card{border:2px solid var(--c);border-radius:14px;padding:14px;margin:16px 0;background:#070c18}.card:nth-of-type(3n+2){border-color:var(--g)}.card:nth-of-type(3n){border-color:var(--p)}
.hd{display:flex;gap:10px;align-items:center;justify-content:space-between}.hd{padding-bottom:10px}.hd h3{font-size:22px;margin:0;line-height:1.25}
.fav{flex:none;min-height:44px;padding:0 14px;border-radius:99px;border:2px solid var(--p);background:#2a0a20;font-weight:800;font-size:14px}.fav[aria-pressed=true]{background:#d91391}
.r{border-top:1px solid #24405a;padding:12px 0;display:grid;grid-template-columns:86px minmax(0,1fr);gap:10px}.r:first-of-type{margin-top:10px}.r .d{font-weight:900;font-size:18px;line-height:1.2}.r .d span{display:block;font-size:14px}.k{display:inline-block;font-size:13px;font-weight:800;border-radius:5px;padding:1px 8px;margin-top:4px;background:#08636f}.k.s{background:#17690a}
.r .l{font-weight:700}.r .x{font-size:14px;color:#c3d0e0;overflow-wrap:anywhere}.a{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}.b{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 14px;border-radius:99px;border:1.5px solid var(--c);background:#08283a;font-size:14px;font-weight:800}
.b.go{border-color:#dff;background:linear-gradient(90deg,#d91391,#067f98)}.send{width:100%;min-height:50px;border-color:var(--g);background:#0f3d0a;font-size:16px;margin-top:6px}
.more{font-size:14px;color:#c3d0e0;margin:4px 0 8px}.pick{display:flex;flex-wrap:wrap;gap:8px}.pick [aria-pressed=true]{background:#08636f;border-color:#fff}
dialog{width:min(460px,calc(100% - 24px));border:2px solid var(--c);border-radius:16px;background:#0b1424;color:#fff;padding:18px}dialog::backdrop{background:rgba(0,0,0,.75)}dialog h3{margin:0 0 8px;font-size:20px}dialog .b{width:100%;min-height:50px;margin-top:8px;font-size:16px}.msg{white-space:pre-wrap;background:#04070f;border-radius:10px;padding:12px;font-size:15px;overflow-wrap:anywhere}.nt{font-size:14px;color:#c3d0e0}
footer{color:#c3d0e0;font-size:14px;padding:18px 0 40px}[hidden]{display:none!important}
</style></head><body>
<div class="top"><div class="w"><h1>マイ推しの見本</h1><p>OSHINAVI にはまだ出していない見本よ。チケットは 1/1 夜の本物の登録から。</p></div></div>
<nav><div class="w"><button id="t1" aria-pressed="true">3つのボタン</button><button id="t2" aria-pressed="false">時刻順の表</button></div></nav>
<main class="w"><section id="s1"><div class="my"><h2>♥ マイ推し</h2><div id="my"></div><p class="nt" style="margin-top:10px;color:#ffd3ee">会員登録なしで使えます。名前はこの携帯の中だけに残るので、しばらく来ないと消えることがあります。</p></div><div id="cards"></div></section>
<section id="s2" hidden><h2>売り場ぜんぶを、時刻順に</h2><div class="pick" id="pn"></div><p class="more" id="cnt"></p><div class="pick" id="pk"></div><div id="tb"></div></section>
<footer>発売日や締切は変わることがあるので、買う前に売り場で確かめてください。</footer></main>
<dialog id="dg"></dialog>
<script>{
const D=__DATA__,$=i=>document.getElementById(i),E=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
let my=[];try{my=JSON.parse(localStorage.getItem('oshi_my')||'[]')}catch(e){}
const save=()=>{try{localStorage.setItem('oshi_my',JSON.stringify(my))}catch(e){}};
const W='日月火水木金土',md=d=>{const [y,m,x]=d.split('-').map(Number);return m+'/'+x+'('+W[new Date(y,m-1,x).getDay()]+')'};
const when=r=>md(r.d)+(r.t?' '+r.t:'')+(r.k=='発売'?' 発売':' まで受付中'),url=a=>'https://oshinavi.jp/artist/'+a.num+'.html';
const cal=(a,r)=>{const z=s=>s.replace(/-/g,''),q=new URLSearchParams({action:'TEMPLATE',text:a.n+' '+(r.k=='発売'?'発売':'締切')+'：'+r.l,details:r.n+'\n'+r.p+'\n'+url(a),ctz:'Asia/Tokyo'});
 let s,e;if(r.t){const [h,m]=r.t.split(':').map(Number),[y,o,x]=r.d.split('-').map(Number),f=t=>t.getFullYear()+String(t.getMonth()+1).padStart(2,0)+String(t.getDate()).padStart(2,0)+'T'+String(t.getHours()).padStart(2,0)+String(t.getMinutes()).padStart(2,0)+'00';const b=r.k=='発売'?new Date(y,o-1,x,h,m):new Date(y,o-1,x,h,m-30);s=f(b);e=f(new Date(+b+1800000))}
 else{const [y,o,x]=r.d.split('-').map(Number),n=new Date(y,o-1,x+1);s=z(r.d);e=''+n.getFullYear()+String(n.getMonth()+1).padStart(2,0)+String(n.getDate()).padStart(2,0)}
 q.set('dates',s+'/'+e);return'https://calendar.google.com/calendar/render?'+q};
const row=(a,i,t)=>{const r=a.r[i];return`<div class="r"><div class="d">${md(r.d)}<span>${E(r.t)}</span><i class="k ${r.k=='発売'?'s':''}" style="font-style:normal">${r.k=='発売'?'発売':'締切'}</i></div><div><div class="l">${E(r.l)}</div><div class="x">${E(r.n)}${r.p?'<br>'+E(r.p):''}${r.e?'<br>受付は '+md(r.e)+' '+E(r.et||'')+' まで':''}</div><div class="a"><a class="b go" href="${E(r.u)}" target="_blank" rel="noopener">${E(r.v)}</a><button class="b" data-cal="${E(a.n)}|${i}">カレンダーに追加</button></div></div></div>`};
const draw=()=>{$('my').innerHTML=my.length?'<ul>'+D.filter(a=>my.includes(a.n)).sort((x,y)=>(x.r[0].d+x.r[0].t.padStart(5,0)).localeCompare(y.r[0].d+y.r[0].t.padStart(5,0))).map(a=>`<li><div><b>${E(a.n)}</b><small>次は ${E(when(a.r[0]))}</small></div><button class="fav" data-fav="${E(a.n)}" aria-pressed="false">はずす</button></li>`).join('')+'</ul><button class="b send" data-self="1">マイ推しを自分に送る</button>':'<p>下の「♡ マイ推し」を押すと、ここに名前と、次の発売や締切が並びます。</p>';
 $('cards').innerHTML=D.map(a=>{const on=my.includes(a.n);return`<article class="card"><div class="hd"><h3>${E(a.n)}</h3><button class="fav" data-fav="${E(a.n)}" aria-pressed="${on}">${on?'♥ 入ってる':'♡ マイ推し'}</button></div>${a.r.slice(0,2).map((r,i)=>row(a,i)).join('')}${a.r.length>2?`<p class="more">ほかに ${a.r.length-2}件の受付</p>`:''}<button class="b send" data-send="${E(a.n)}">友だちに送る</button></article>`}).join('')};
let who='桂文枝',vend='';
const table=()=>{const a=D.find(x=>x.n==who),vs=[...new Set(a.r.map(r=>r.v))];$('pn').innerHTML=D.filter(x=>x.r.length>2).map(x=>`<button class="b" data-who="${E(x.n)}" aria-pressed="${x.n==who}">${E(x.n)}</button>`).join('');
 $('pk').innerHTML=vs.length>1?['',...vs].map(v=>`<button class="b" data-v="${E(v)}" aria-pressed="${v==vend}">${E(v||'ぜんぶの売り場')}</button>`).join(''):'';const L=a.r.map((r,i)=>i).filter(i=>!vend||a.r[i].v==vend);$('cnt').textContent=who+'：受付 '+a.r.length+'件・売り場 '+vs.length+'つ（'+vs.join('、')+'）';$('tb').innerHTML=L.map(i=>row(a,i)).join('')};
const open=h=>{$('dg').innerHTML=h+'<button class="b" data-x="1">閉じる</button>';$('dg').showModal()};
document.addEventListener('click',async ev=>{const b=ev.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.fav){my=my.includes(d.fav)?my.filter(x=>x!=d.fav):[...my,d.fav];save();draw()}
 else if(d.who){who=d.who;vend='';table()}else if('v' in d){vend=d.v;table()}else if(d.x)$('dg').close();
 else if(b.id=='t1'||b.id=='t2'){const o=b.id=='t1';$('s1').hidden=!o;$('s2').hidden=o;$('t1').setAttribute('aria-pressed',o);$('t2').setAttribute('aria-pressed',!o);scrollTo(0,0)}
 else if(d.cal){const [n,i]=d.cal.split('|'),a=D.find(x=>x.n==n),r=a.r[i];open(`<h3>カレンダーに追加</h3><p class="msg">${E(a.n)}\n${E(r.l)}\n${E(when(r))}</p><a class="b go" href="${E(cal(a,r))}" target="_blank" rel="noopener">Google カレンダーに入れる</a><p class="nt">発売日や締切があとで変わっても、カレンダーの予定は自動では直りません。iPhone のカレンダー用のボタンは、この見本では動かせないので付けていません。</p>`)}
 else if(d.send){const a=D.find(x=>x.n==d.send),r=a.r[0],m=a.n+'のチケット、'+when(r)+'だよ！\n'+r.l+'\n'+url(a);open(`<h3>友だちに送る</h3><p class="msg" id="mm">${E(m)}</p><a class="b go" href="https://line.me/R/share?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">LINE で送る</a><button class="b" data-copy="1">文とリンクをコピー</button>`)}
 else if(d.self){const L=D.filter(a=>my.includes(a.n)),m='わたしのマイ推し（'+L.map(a=>a.n).join('、')+'）\nhttps://oshinavi.jp/?my='+L.map(a=>a.num).join('-');open(`<h3>マイ推しを自分に送る</h3><p>このリンクを取っておけば、消えた時も、別の携帯でも元に戻せます。</p><p class="msg" id="mm">${E(m)}</p><a class="b go" href="https://line.me/R/share?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">LINE で送る</a><button class="b" data-copy="1">文とリンクをコピー</button><button class="b" data-try="${L.map(a=>a.num).join('-')}">消えた時に戻すのを試す</button><p class="nt">見本なので、上のリンクはまだ働きません。戻る動きは「試す」で見られます。</p>`)}
 else if(d.try){my=[];save();draw();b.textContent='消えたわ…リンクを開くと';b.disabled=true;setTimeout(()=>{my=D.filter(a=>d.try.split('-').includes(String(a.num))).map(a=>a.n);save();draw();$('dg').close();scrollTo(0,0)},1800)}
 else if(d.copy){try{await navigator.clipboard.writeText($('mm').textContent);b.textContent='コピーしたわ'}catch(e){getSelection().selectAllChildren($('mm'));b.textContent='上の文を長押しでコピーしてね'}}});
draw();table();
}</script></body></html>'''
os.makedirs('tmp/x0101/council/mock', exist_ok=True)
open('tmp/x0101/council/mock/index.html', 'w', encoding='utf-8').write(T.replace('__DATA__', json.dumps(D, ensure_ascii=False).replace('</', '<\\/')))
