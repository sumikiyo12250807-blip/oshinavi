# 50音の板 → 携帯と同じ12個のボタン（続けて押す・フリック）＋一覧をネオンの見た目に（1回だけ回す）
import io
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
a = s.index('# 一覧の50音の板（2027-01-01）'); b = s.index('PAD_JS = r"""<script>')
s = s[:a] + r'''# 一覧の文字盤（2027-01-01 すちこ「普通の携帯のボタンみたいに操作できないとだめよね」）＝12個のボタン・続けて押す／フリック。JS が無ければ出ない
PAD_HTML = """<style>body{background:#05060d;color:#f2f6ff}a{color:#7fe9ff}.note{color:#b9c4dd}h1{font-size:22px;text-shadow:0 0 12px rgba(255,63,168,.9)}
#q{display:block;width:100%;max-width:440px;margin:10px auto;box-sizing:border-box;font-size:19px;font-weight:bold;padding:13px 16px;border:2px solid #ff3fa8;border-radius:14px;background:#0c1022;color:#fff;box-shadow:0 0 14px rgba(255,63,168,.55);outline:none;-webkit-appearance:none}
#q::placeholder{color:#a9b3d0;font-weight:normal;font-size:16px}#q:focus{border-color:#1ee3ff;box-shadow:0 0 16px rgba(30,227,255,.7)}
#pad{position:relative;max-width:440px;margin:12px auto;padding:10px;box-sizing:border-box;border:1.5px solid #1ee3ff;border-radius:18px;background:linear-gradient(160deg,#101735,#090b18 60%,#1c0a22);box-shadow:0 0 16px rgba(30,227,255,.4)}
#pad[hidden],#up[hidden]{display:none}.pk{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
#pad button{position:relative;min-width:0;height:54px;padding:0;border:1.5px solid #27c8ea;border-radius:13px;background:linear-gradient(#1b2750,#0d1430);color:#fff;font-size:22px;font-weight:bold;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;box-shadow:0 3px 0 #06324a,0 0 8px rgba(30,227,255,.3)}
#pad button.f{font-size:13px;line-height:1.25;border-color:#ff3fa8;background:linear-gradient(#4a1240,#260a24);box-shadow:0 3px 0 #4d0b35,0 0 8px rgba(255,63,168,.35)}
#pad button.dn{transform:translateY(3px);background:#e4007f;border-color:#ffb0dc;box-shadow:0 0 18px rgba(255,63,168,.95)}
#pop{position:absolute;z-index:3;width:64px;height:60px;margin:-66px 0 0 -32px;border-radius:14px;background:#39ff6a;color:#03140a;font-size:32px;font-weight:bold;line-height:60px;text-align:center;box-shadow:0 0 20px rgba(57,255,106,.9);pointer-events:none}#pop[hidden]{display:none}
#hit{max-width:440px;margin:8px auto;color:#39ff6a;font-weight:bold}#list ul{list-style:none;padding:0}#list li{margin:8px 0;color:#b9c4dd;font-size:13px;border:1px solid #2a5f86;border-radius:12px;background:#0c1124;padding-right:10px;display:flex;align-items:center;justify-content:space-between}#list li[hidden]{display:none}
#list li a{flex:1;padding:12px 14px;color:#fff;font-size:16px;font-weight:bold;text-decoration:none}#list h2{font-size:15px;color:#ff8fce;border:0}
#up{position:fixed;right:14px;bottom:18px;width:48px;height:48px;border-radius:50%;border:1.5px solid #1ee3ff;background:#0b1020;color:#fff;font-size:20px}</style>
<div id="pad" hidden><div class="pk"></div><div id="pop" hidden></div></div>
<button type="button" id="up" aria-label="上にもどる" hidden>↑</button>"""
''' + s[b:]
a = s.index("I('pad').hidden=false;\n"); b = s.index("q.addEventListener('input',function(){pad=false;find()});")
s = s[:a] + r'''/* 携帯と同じ12個のボタン。[真ん中,左,上,右,下]＝フリックの向き */
var K=['あいうえお','かきくけこ','さしすせそ','たちつてと','なにぬねの','はひふへほ','まみむめも','や ゆ よ','らりるれろ','わをんー '],E=['@','abc','def','ghi','jkl','mno','pqrs','tuv','wxyz','.-!'],M=['1','2','3','4','5','6','7','8','9','0'];
var sets=[K,E,M],nm=['あいう','ABC','123'],mode=0,last=null,lt=0,idx=0,box=I('pad').firstChild,pop=I('pop');
var V='かがかきぎきくぐくけげけこごこさざさしじしすずすせぜせそぞそただたちぢちつっづつてでてとどとはばぱはひびぴひふぶぷふへべぺへほぼぽほあぁあいぃいうぅうえぇえおぉおやゃやゆゅゆよょよわゎわ';
function draw(){var k=sets[mode],h='',f=[['bs','1文字<br>消す'],['cl','全部<br>消す'],['sw',nm[(mode+1)%3]+'<br>に変える']];
for(var r=0;r<3;r++){for(var c=0;c<3;c++){var t=k[r*3+c];h+='<button type="button" data-k="'+(r*3+c)+'"'+(mode===1?' style="font-size:16px"':'')+'>'+(mode===1?t.toUpperCase():t[0])+'</button>'}h+='<button type="button" class="f" id="'+f[r][0]+'">'+f[r][1]+'</button>'}
h+=(mode===0?'<button type="button" class="f" id="dk" style="font-size:16px">゛゜小</button>':'<button type="button" class="f" id="sp">空白</button>')+'<button type="button" data-k="9">'+k[9].trim().slice(0,mode===1?3:1)+'</button><button type="button" class="f" id="nx">次の字<br>→</button><button type="button" class="f" id="go">名前を<br>見る ↓</button>';box.innerHTML=h}
function put(v){pad=true;q.value=v;find()}
function tap(i){var t=sets[mode][i].replace(/ /g,''),w=Date.now();   /* 続けて押すと あ→い→う */
if(last===i&&w-lt<1200&&t.length>1){idx=(idx+1)%t.length;put(q.value.slice(0,-1)+t[idx])}else{idx=0;put(q.value+t[0])}last=i;lt=w}
function fn(id){last=null;var v=q.value,c=v.slice(-1),p;
if(id==='bs')put(v.slice(0,-1));else if(id==='cl')put('');else if(id==='sw'){mode=(mode+1)%3;draw()}else if(id==='sp')put(v+' ');
else if(id==='dk'){p=c?V.indexOf(c):-1;if(p>=0)put(v.slice(0,-1)+V[p+1])}else if(id==='go'&&hit.textContent)hit.scrollIntoView()}
var cur=null;
function dir(e){var x=e.clientX-cur.x,y=e.clientY-cur.y;return Math.max(Math.abs(x),Math.abs(y))<18?0:Math.abs(x)>Math.abs(y)?(x<0?1:3):(y<0?2:4)}
function chr(){var t=sets[mode][cur.k];return cur.d&&t[cur.d]&&t[cur.d]!==' '?t[cur.d]:t[0]}
box.addEventListener('pointerdown',function(e){var b=e.target.closest('button');if(!b||cur)return;e.preventDefault();cur={b:b,x:e.clientX,y:e.clientY,k:b.getAttribute('data-k'),d:0,id:e.pointerId};b.classList.add('dn');try{b.setPointerCapture(e.pointerId)}catch(_){}
if(cur.k!==null){pop.style.left=b.offsetLeft+b.offsetWidth/2+'px';pop.style.top=b.offsetTop+'px';pop.textContent=chr();pop.hidden=false}});
box.addEventListener('pointermove',function(e){if(!cur||cur.k===null||e.pointerId!==cur.id)return;cur.d=dir(e);pop.textContent=chr()});
function end(e,ok){if(!cur||e.pointerId!==cur.id)return;var c=cur,h=c.k!==null?chr():'';c.b.classList.remove('dn');pop.hidden=true;cur=null;if(!ok)return;
if(c.k===null)fn(c.b.id);else if(c.d&&h!==sets[mode][c.k][0]){last=null;put(q.value+h)}else tap(+c.k)}
box.addEventListener('pointerup',function(e){end(e,true)});box.addEventListener('pointercancel',function(e){end(e,false)});
box.addEventListener('contextmenu',function(e){e.preventDefault()});
box.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||e.detail)return;var k=b.getAttribute('data-k');k===null?fn(b.id):tap(+k)});   /* キーボードで押した時 */
draw();I('pad').hidden=false;
''' + s[b:]
# 板が先・説明は一覧の下へ（検索窓を上に）
a = s.index("         # 🆕10/27 すちこ「A」＝全部の名簿とは言わない"); b = s.index("         # 🆕2026-10-24 すちこ「検索窓あってもいいかもよ」")
s = s[:a] + s[b:]
rep('''         'style="width:100%;max-width:420px;box-sizing:border-box;font-size:16px;padding:10px 12px;margin:4px 0 4px;'
         'border:1px solid #888;border-radius:8px">',
''', '''         'aria-label="アーティスト名で探す">',
''')
rep("    o.append(PAD_JS)\n", '''    # 🆕10/27 すちこ「A」＝全部の名簿とは言わない（売り場に出演者が書いてある公演だけ・フェスの出演者を全部は拾えない）
    o.append('<p class="note">売り場に出演者の名前が書いてある公演から作った一覧です。フェスの出演者や、主催の名前だけの公演は'
             '入っていないことがあるので、見つからない時は <a href="index.html">OSHINAVI トップの検索</a> で探してね。</p>')
    o.append(PAD_JS)
''')
rep('''<a href="index.html">OSHINAVI</a></p>', "<h1>アーティスト別''', '''<a href="index.html">← OSHINAVI トップへ</a></p>', "<h1>アーティスト別''')
rep("re.sub(r\"\\s*<url>", "re.sub(r\"\\s*<url>") if False else None
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
# 番人：<li data-y=...> も数える
p = 'tools/gate_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); rep("r'<li><a href=", "r'<li(?: data-y=\"[^\"]*\")?><a href="); io.open(p, 'w', encoding='utf-8', newline='').write(s)
# 確かめの道具＝指の動きで押す
p = 'tmp/x0101/council/test_list.py'; s = io.open(p, encoding='utf-8', newline='').read()
a = s.index("hit=s=>"); b = s.index("f.onload=")
s = s[:a] + '''ev=(b,t,x,y)=>b.dispatchEvent(new f.contentWindow.PointerEvent(t,{bubbles:true,cancelable:true,pointerId:1,clientX:x,clientY:y})),press=(b,dx,dy)=>{ev(b,'pointerdown',100,100);ev(b,'pointermove',100+dx,100+dy);ev(b,'pointerup',100+dx,100+dy)},
R=['あいうえお','かきくけこ','さしすせそ','たちつてと','なにぬねの','はひふへほ','まみむめも','や ゆ よ','らりるれろ','わをんー '],DX=[0,-40,0,40,0],DY=[0,0,-40,0,40],B=k=>Q('#pad [data-k="'+k+'"]'),
flick=c=>{const k=R.findIndex(r=>r.includes(c)),d=R[k].indexOf(c);press(B(k),DX[d],DY[d])},multi=c=>{const k=R.findIndex(r=>r.includes(c)),n=R[k].replace(/ /g,'').indexOf(c);press(Q('#nx'),0,0);for(let i=0;i<=n;i++)press(B(k),0,0)},F=i=>press(Q('#'+i),0,0);
''' + s[b:]
a = s.index("for(const w of ["); b = s.index("Q('#q').value='水谷'")
s = s[:a] + '''for(const [n,h] of [['フリック',flick],['続けて押す',multi]])for(const w of ['みす','みすたに','くろゆめ','ひす']){F('cl');for(const c of w)h(c);P(n+' '+w+' → 窓「'+Q('#q').value+'」 '+Q('#hit').textContent+' / '+N().slice(0,5).join('、'))}
F('cl');flick('は');F('dk');P('は゛ → '+Q('#q').value);F('dk');P('もう1回 → '+Q('#q').value);F('bs');P('1文字消す → 「'+Q('#q').value+'」');F('sw');press(B(1),0,0);press(Q('#nx'),0,0);for(let i=0;i<4;i++)press(B(6),0,0);P('ABC a,s → 「'+Q('#q').value+'」 '+Q('#hit').textContent+' / '+N().slice(0,5).join('、'));F('sw');F('cl');press(B(8),0,0);P('123 9 → 「'+Q('#q').value+'」 '+N().slice(0,4).join('、'));
''' + s[b:]
rep("Q('#cl').click();P('全部消す", "F('cl');P('全部消す")
rep('''for(const c of 'みす')d.querySelector('#pad button[data-c="'+c+'"]').click()''', '''const w=document.getElementById('b').contentWindow,q=d.getElementById('q');q.value='みす';q.dispatchEvent(new w.Event('input'));const b=d.querySelector('#pad [data-k="3"]');b.dispatchEvent(new w.PointerEvent('pointerdown',{bubbles:true,pointerId:1,clientX:50,clientY:50}));b.dispatchEvent(new w.PointerEvent('pointermove',{bubbles:true,pointerId:1,clientX:10,clientY:50}))''')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
