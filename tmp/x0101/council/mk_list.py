# アーティスト一覧：貼りつく白い帯をやめて、押した字が検索窓に入る50音の板にする（1回だけ回す）
import io
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
a = s.index("         '<p class=\"note\" id=\"hit\" aria-live=\"polite\"></p>']\n"); b = s.index("    o.append('<div id=\"list\">')\n")
s = s[:a] + '''         ]
    # 🆕2027-01-01 すちこ「白い50音が出て来て、消えないのね それがしんどい」「50音の押した字が検索窓に反映されるのかと思った」
    #   ＝上に貼りつけない・押した字が検索窓に入り、その字で始まる名前（読み）だけ出る。携帯の文字盤は検索窓を押した時だけ
    o.append(PAD_HTML)
    o.append('<p class="note" id="hit" aria-live="polite"></p>')
''' + s[b:]
x = '''            o.append(f'<li><a href="{OUT_DIR}/{n}.html">{esc(nm)}</a>（{cnt}件）</li>')\n'''; assert s.count(x) == 1
s = s.replace(x, '''            y = kana_key(nm)   # 読み（漢字の名前だけ持たせる＝軽くする）
            y = f' data-y="{esc(y)}"' if re.search(r"[一-鿿㐀-䶿々〆]", nm) else ""
            o.append(f'<li{y}><a href="{OUT_DIR}/{n}.html">{esc(nm)}</a>（{cnt}件）</li>')\n''')
a = s.index("    # JS が動けば＝選んだ行だけ出す"); b = s.index('    o.append("</body></html>")\n    with open("artists.html"'); s = s[:a] + '    o.append(PAD_JS)\n' + s[b:]
pad = r'''# 一覧の50音の板（2027-01-01）。JS が無ければ板は出ず、名前が全部出る
def _pad():
    cols = ["あいうえお", "かきくけこ", "さしすせそ", "たちつてと", "なにぬねの", "はひふへほ", "まみむめも", "や ゆ よ", "らりるれろ", "わ ん ー"]
    key = lambda c: "<i></i>" if c == " " else f'<button type="button" data-c="{c}">{c.upper()}</button>'
    kana = "".join(key(c[i]) for i in range(5) for c in cols)
    abc = "".join(key(c) for c in "abcdefghijklmnopqrstuvwxyz0123456789")
    return ("""<style>#pad{background:#0b1020;border:1.5px solid #1ee3ff;border-radius:12px;padding:8px;margin:8px 0;max-width:520px;box-sizing:border-box}
#pad[hidden],#pad [hidden],#up[hidden]{display:none}.pk{display:grid;grid-template-columns:repeat(10,1fr);gap:4px}
#pad button{min-width:0;height:42px;padding:0;border:1px solid #2b6f8c;border-radius:7px;background:#14203a;color:#fff;font-size:17px;font-weight:bold;touch-action:manipulation}
#pad button:active{background:#e4007f}.pt{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:8px}#pad .pt button{font-size:14px;border-color:#ff3fa8}
#up{position:fixed;right:14px;bottom:18px;width:48px;height:48px;border-radius:50%;border:1.5px solid #1ee3ff;background:#0b1020;color:#fff;font-size:20px}</style>"""
            '<p class="note">文字を押すと上の窓に入って、その字で始まる名前が出ます。濁点（゛）や小さい字はそのままの字で大丈夫です。</p>'
            f'<div id="pad" hidden><div class="pk" id="pk1">{kana}</div><div class="pk" id="pk2" hidden>{abc}</div>'
            '<div class="pt"><button type="button" id="sw">ABC</button><button type="button" id="bs">1文字消す</button><button type="button" id="cl">全部消す</button></div></div>'
            '<button type="button" id="up" aria-label="上にもどる" hidden>↑</button>')


PAD_HTML = _pad()
PAD_JS = r"""<script>(function(){
var D=document,I=function(x){return D.getElementById(x)},q=I('q'),hit=I('hit'),A=function(s){return [].slice.call(D.querySelectorAll(s))},sec=A('#list section'),li=A('#list li'),pad=false;
var big={'ぁ':'あ','ぃ':'い','ぅ':'う','ぇ':'え','ぉ':'お','っ':'つ','ゃ':'や','ゅ':'ゆ','ょ':'よ','ゎ':'わ'};
function n(s){return s.normalize('NFKC').toLowerCase().replace(/[\u30a1-\u30f6]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)})
.normalize('NFD').replace(/[\u3099\u309a]/g,'').normalize('NFC').replace(/[ぁぃぅぇぉっゃゅょゎ]/g,function(c){return big[c]}).replace(/[\s・･「」『』【】〔〕［］\[\]()"']/g,'')}
var key=li.map(function(x){return n(x.querySelector('a').textContent)}),yo=li.map(function(x,i){var y=x.getAttribute('data-y');return y?n(y):key[i]});
function find(){var v=n(q.value),c=0;
if(!v){sec.forEach(function(s){s.hidden=true});hit.textContent='';return}
li.forEach(function(x,i){var ok=pad?(yo[i].indexOf(v)===0||key[i].indexOf(v)===0):(key[i].indexOf(v)>=0||yo[i].indexOf(v)>=0);x.hidden=!ok;if(ok)c++});
sec.forEach(function(s){s.hidden=!s.querySelector('li:not([hidden])')});
hit.textContent=c?'「'+q.value+'」'+(pad?'で始まる名前：':'が入っている名前：')+c+'組':'「'+q.value+'」は見つかりませんでした。トップの検索も試してください。'}
I('pad').hidden=false;
I('pad').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var c=b.getAttribute('data-c');
if(b.id==='sw'){var k=I('pk1').hidden;I('pk1').hidden=!k;I('pk2').hidden=k;b.textContent=k?'ABC':'あいう';return}
pad=true;q.value=c?q.value+c:b.id==='bs'?q.value.slice(0,-1):'';find()});
q.addEventListener('input',function(){pad=false;find()});
var up=I('up');window.addEventListener('scroll',function(){up.hidden=window.scrollY<500});up.addEventListener('click',function(){window.scrollTo(0,0)});
var h=(location.hash.match(/^#r-(.+)$/)||[])[1];if(q.value)find();else sec.forEach(function(s){s.hidden=s.getAttribute('data-r')!==h});
})();</script>"""


'''
k = 'def build(today):\n'; assert s.count(k) == 1; s = s.replace(k, pad + k)
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
