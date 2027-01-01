# トップの検索窓も同じ探し方に（すちこ「いいと思う👍」・1回だけ回す）
import io, os
def sub_text(s, pairs, nl='\n'):
    for a, b in pairs:
        a, b = a.replace('\n', nl), b.replace('\n', nl); assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
    return s
# --- 道具＝js/find.js を毎回作る（探し方の部品は一覧のページと同じ物を切り出して使う）
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
s = sub_text(s, [('def build(today):\n', r'''def find_js(events, names, em_ids):
    """🆕2027-01-01 すちこ「いいと思う👍」＝トップの検索窓も アーティスト一覧と同じ探し方（読み・ローマ字・飾りの字）。js/find.js＝検索窓に触った時だけ読む。
    探し方の部品（n・plain・roma・any）は PAD_JS から切り出す＝直す所は1か所"""
    core = PAD_JS[PAD_JS.index("var big="):PAD_JS.index("var parts=")] + PAD_JS[PAD_JS.index("function any("):PAD_JS.index("function find()")]
    ky = kanji_readings([norm((e.get("artist") or "") + (e.get("name") or "")) for e in events])
    rows = [[nm, latin_yomi(nm), ids] for nm, ids in zip(names, em_ids) if re.search(r"[A-Za-zΛλЯ∀ØΣ]", unicodedata.normalize("NFKC", nm))]
    d = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    return ("(function(){var KY=" + d(ky) + ",RO=" + d(ROMA) + ",L=" + d(rows) + ";\n" + core + r"""
var R=L.map(function(x){var a=x[1].split(' ');return a.map(function(_,i){return a.slice(i).join('').replace(/ー/g,'')})}),C=new Map();
function seg(t){var r=C.get(t);if(r)return r;var a=t.split(/[\s・･「『【〔［（(\/、,&＆:：]+/).map(n).filter(Boolean),k=a.join(''),p=0,o=[0];a.forEach(function(x){p+=x.length;o.push(p)});o.pop();r={a:a,k:k,p:plain(k),o:o};C.set(t,r);return r}
/* q を入れると「この公演は当たるか」を返す関数をくれる。1文字・数字だけの時は何もしない（null） */
window.oshiFind=function(q){var v=n(q),w=plain(v),b=v.replace(/ー/g,''),ro=/^[a-z]{3,}$/.test(v)?roma(v):'';if(v.length<2||!/[a-zぁ-ん一-鿿]/.test(v))return null;
var ids=new Set(),nm=new Set();if(/^[ぁ-んー]+$/.test(v))L.forEach(function(x,i){if(b.length>2?R[i].some(function(t){return t.indexOf(b)===0}):R[i][0]===b){nm.add(x[0]);x[2].forEach(function(d){ids.add(d)})}});
return function(text,id){if(id!==undefined?ids.has(id):nm.has(text))return true;var s=seg(text);if(s.a.indexOf(v)>=0)return true;if(v.length<3)return false;
return s.k.indexOf(v)>=0||(w.length>2&&s.p.indexOf(w)>=0)||s.o.some(function(p){return any(s.k,p,v)||(ro.length>1&&any(s.k,p,ro))})}};
})();
""")


def build(today):
'''), ('    json.dump({"n": nm_of, "e": {k: v for k, v in em.items() if v}}, open("js/ev_artists.json"', '''    back = defaultdict(list)
    for eid, ns in em.items():
        for x in ns:
            back[x].append(eid)
    open("js/find.js", "w", encoding="utf-8", newline="\\n").write(find_js([e for e in A.extract_events_array("index.html") if e.get("verified") is True],
                                                                         list(nm_of.values()), [back[x] for x in nm_of]))
    json.dump({"n": nm_of, "e": {k: v for k, v in em.items() if v}}, open("js/ev_artists.json"''')], nl)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
# --- index.html
LK = 'tmp/x1112/index.lock'; fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    s = sub_text(s, [
        ('  let searchQuery  = "";\n', '''  let searchQuery  = "";
  // 🆕2027-01-01 すちこ「M!LK みるく MILK milk m!lk どれでもヒットしなきゃダメよね」「いいと思う👍」＝読み・ローマ字・飾りの字でも当てる（js/find.js＝tools/build_artist_pages.py が作る）
  //   手で打った時は足して出す。リンク（?q=）・候補・記事から来た時は、書いてある字で当たらない時だけ使う＝別の組を混ぜない
  let searchLoose = false, findTest = null;
  function literalHit(ev) { return (ev.artist + " " + ev.name).toLowerCase().includes(searchQuery.toLowerCase()); }
  function setFindTest() { findTest = searchQuery && window.oshiFind && (searchLoose || !EVENTS.some(e => e.verified === true && literalHit(e))) ? window.oshiFind(searchQuery) : null; }
  function loadFind() {
    if (loadFind.done) return; loadFind.done = true;
    const s = document.createElement("script"); s.src = "js/find.js"; s.onload = () => { if (searchQuery) { applyFilters(); if (searchLoose) window.__oshiSuggest(); } };
    s.onerror = () => { loadFind.done = false; }; document.head.appendChild(s);
  }
'''),
        ('haystack.includes(searchQuery.toLowerCase()) || (!!_dqv && eventOnDate(ev, _dqv));', 'haystack.includes(searchQuery.toLowerCase()) || (!!_dqv && eventOnDate(ev, _dqv)) || (!!findTest && findTest(ev.artist + " " + ev.name, ev.id));'),
        ('  function applyFilters() {\n', '  function applyFilters() {\n    if (searchQuery) loadFind();\n    setFindTest();\n'),
        ('      searchQuery = q;\n      applyFilters();\n      showSuggest(searchQuery);\n    });\n', '      searchQuery = q; searchLoose = true;\n      applyFilters();\n      showSuggest(searchQuery);\n    });\n    searchInput.addEventListener("focus", loadFind, { once: true });   // 触った時に探し方の表を読む\n    window.__oshiSuggest = () => { if (document.activeElement === searchInput) showSuggest(searchQuery); };\n'),
        ('          searchQuery = item.textContent.trim();\n', '          searchQuery = item.textContent.trim(); searchLoose = false;\n'),
        ('        searchQuery = q;\n        if (isNarrowed()) clearNarrowing();\n', '        searchQuery = q; searchLoose = false;\n        if (isNarrowed()) clearNarrowing();\n'),
        ('      const matches = allLabels.filter(label => label.toLowerCase().includes(q)).slice(0, 10);\n', '''      const lit = allLabels.filter(label => label && label.toLowerCase().includes(q));
      const more = findTest ? allLabels.filter(label => label && !label.toLowerCase().includes(q) && findTest(label)) : [];
      const matches = (more.length ? lit.concat(more).sort((x, y) => x.length - y.length) : lit).slice(0, 10);   // 短い名前（その名前そのもの）を先に
'''),
    ], '\r\n')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
finally: os.remove(LK)
# --- 写しで確かめる道具
t = io.open('tmp/x0101/council/test_card.py', encoding='utf-8').read()
t = t.replace("site2/", "site4/").replace("'js/ev_artists.json')", "'js/ev_artists.json', 'js/find.js')").replace('cht2', 'cht4').replace('chp2', 'chp4').replace('card.png', 'top.png')
a = t.index("(async()=>"); b = t.index("}catch(e)")
t = t[:a] + '''(async()=>{try{localStorage.clear();await L('index.html');await W(3000);const q=Q('#searchInput'),type=async v=>{q.focus();q.value=v;q.dispatchEvent(new Event('input'));await W(300)},C=()=>[...D().querySelectorAll('.event-card')].map(c=>c.querySelector('.event-artist,.event-name').textContent.trim().slice(0,24)),S=()=>[...D().querySelectorAll('.suggest-item')].map(x=>x.textContent.slice(0,16)).slice(0,4).join('／');
await type('み');await W(3000);P('読んだ '+!!f.contentWindow.oshiFind);
for(const [v,w] of [['みるく','M!LK'],['MILK','M!LK'],['milk','M!LK'],['m!lk','M!LK'],['M!LK','M!LK'],['みとりず','見取り図'],['mitorizu','見取り図'],['みずたにゆたか','水谷'],['くろゆめ','黒夢'],['びっぐまま','BIGMAMA'],['すみか','sumika'],['みーしゃ','MISIA'],['おれんじれんじ','ORANGE RANGE'],['もーつぁると','モーツァルト'],['ひかわきよし','氷川きよし'],['1月10日',''],['1/10',''],['怪談',''],['キッズ',''],['あ',''],['ばら',''],['zzzzqq','']]){const t0=performance.now();await type(v);const r=C();P((w&&!r.some(x=>x.includes(w))?'× ':'')+v+' → '+Q('#resultCount').textContent+'件 '+r.slice(0,3).join('、')+' ［候補 '+S()+'］ '+Math.round(performance.now()-t0-300)+'ms')}
for(const v of ['M!LK','黒夢','みるく']){await L('index.html?q='+encodeURIComponent(v));await W(4000);P('リンクで '+v+' → '+Q('#resultCount').textContent+'件 '+C().slice(0,3).join('、'))}
''' + t[b:]
a = t.index("io.open(S + 'p.html'"); b = t.index("srv.shutdown()"); t = t[:a] + t[b:]
io.open('tmp/x0101/council/test_top.py', 'w', encoding='utf-8').write(t)
