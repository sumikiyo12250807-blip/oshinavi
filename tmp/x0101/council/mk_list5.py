# ①窓を押しても携帯の文字盤を出さない＋切り替えボタン ②漢字1字ごとの何通りもの読みで探す（1回だけ回す）
import io, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
rep('def build(today):\n', r'''def kanji_readings(names):
    """🆕2027-01-01 すちこ「みとりずって入れたらヒットしなかった」（見取り図の機械の読みが みとりりす）＝名前に出る漢字1字ごとに読みを全部持たせ、どの読みでも当たるようにする
    もと＝pykakasi の辞書：1字の読み＋2字の言葉から引き算した読み（同じ形が3語以上）。濁点なし・小さい字は大きく"""
    import pykakasi.kanji as K
    big = str.maketrans("ぁぃぅぇぉっゃゅょゎ", "あいうえおつやゆよわ")
    f = lambda y: unicodedata.normalize("NFD", y).replace("\u3099", "").replace("\u309a", "").translate(big)
    kan = re.compile(r"[一-鿿㐀-䶿]")
    kw, one, pair = K.Kanwa(), defaultdict(set), []
    for code, t in kw._jisyo_table.items():
        for w, ys in t.items():
            for y, con in ys:
                y = f(y)
                if not re.fullmatch(r"[ぁ-んー]+", y):
                    continue
                if len(w) == 1 and len(y) <= 6:
                    one[w].add(y)
                elif len(w) == 2 and kan.match(w[0]) and kan.match(w[1]):
                    pair.append((w, y))
    cnt = defaultdict(int)
    for w, y in pair:
        for r in one[w[0]]:
            if y.startswith(r) and 0 < len(y) - len(r) <= 4:
                cnt[(w[1], y[len(r):])] += 1
        for r in one[w[1]]:
            if y.endswith(r) and 0 < len(y) - len(r) <= 4:
                cnt[(w[0], y[:-len(r)])] += 1
    for (c, r), n in cnt.items():
        if n >= 3:
            one[c].add(r)
    it = K.Itaiji()
    return {c: ",".join(sorted(one[it.convert(c) or c] | one[c])) for c in sorted(set(kan.findall("".join(names)))) if one[it.convert(c) or c] or one[c]}


def build(today):
''')
rep('    o.append(PAD_JS)\n', '    o.append("<script>var KY=" + json.dumps(kanji_readings([norm(x[0]) for x in made]), ensure_ascii=False, separators=(",", ":")) + ";</script>")\n    o.append(PAD_JS)\n')
rep('''placeholder="アーティスト名で探す" autocomplete="off" \'''', '''placeholder="アーティスト名で探す" autocomplete="off" inputmode="none" enterkeyhint="done" \'''')
rep('<div id="pad" hidden>', '<button type="button" id="kb" hidden>漢字・カタカナで打つ</button>\n<div id="pad" hidden>')
rep('#list.s h2{display:none}#list.s ul{margin:0}', '#list.s h2{display:none}#list.s{display:flex;flex-direction:column}#list.s section:not([hidden]),#list.s ul{display:contents}#kb{display:block;width:100%;max-width:440px;min-height:46px;margin:0 auto;border:2px solid var(--p);border-radius:8px;background:#03050b;color:#fff;font-size:15px;font-weight:900;text-shadow:0 0 8px var(--p);box-shadow:0 0 10px -1px var(--p)}#kb[hidden]{display:none}')
a = s.index("li.forEach(function(x,i){var ok=pad?"); b = s.index("sec.forEach(function(s){s.hidden=!s.querySelector", a)
s = s[:a] + '''li.forEach(function(x,i){var o=yo[i].indexOf(v)===0||key[i].indexOf(v)===0?1:!pad&&key[i].indexOf(v)>=0?2:any(key[i],0,v)?3:0;x.hidden=!o;x.style.order=o;if(o)c++});
''' + s[b:]
rep("function find(){var v=", '''/* 名前の頭から、漢字は持っている読みのどれでも当てる（見＝み・けん…） */
function any(k,i,v){if(!v)return true;if(i>=k.length)return false;var c=k.charAt(i),r=KY[c==='々'?k.charAt(i-1):c];if(c===v.charAt(0))return any(k,i+1,v.slice(1));if(!r)return false;if(typeof r==='string')r=KY[c==='々'?k.charAt(i-1):c]=r.split(',');
return r.some(function(y){return y.indexOf(v)===0||(v.indexOf(y)===0&&any(k,i+1,v.slice(y.length)))})}
function find(){var v=''')
rep("(pad?'で始まる名前：':'が入っている名前：')", "(pad?'で始まる名前：':'で見つかった名前：')")
rep("draw();I('pad').hidden=false;\n", '''draw();I('pad').hidden=false;
/* 携帯の文字盤は「漢字・カタカナで打つ」を押した時だけ。ほかの所を触ったらしまう */
var kb=I('kb');kb.hidden=false;
kb.addEventListener('click',function(){var on=I('pad').hidden;q.blur();I('pad').hidden=!on;q.setAttribute('inputmode',on?'none':'text');kb.textContent=on?'漢字・カタカナで打つ':'光るボタンにもどす';last=null;if(!on)q.focus()});
q.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.isComposing)q.blur()});
D.addEventListener('touchstart',function(e){if(e.target!==q&&D.activeElement===q)q.blur()},{passive:true});
''')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
# 読みの手直し（あたしが確かに知っている名前だけ・並び順にも使う）
Y = {'見取り図': 'みとりず', '見取り図リリー': 'みとりずりりー', '反田恭平': 'そりたきょうへい', '桂宮治': 'かつらみやじ', '林家たい平': 'はやしやたいへい', '柳家三三': 'やなぎやさんざ', '三遊亭兼好': 'さんゆうていけんこう', '春風亭一花': 'しゅんぷうていいちはな', '春風亭一之輔': 'しゅんぷうていいちのすけ', '桃月庵白酒': 'とうげつあんはくしゅ', '劇団四季': 'げきだんしき', '九条ジョー': 'くじょうじょー', '三笑亭夢丸': 'さんしょうていゆめまる', '三遊亭好楽': 'さんゆうていこうらく', '石田泰尚': 'いしだやすなお', '家入レオ': 'いえいりれお', '前川清': 'まえかわきよし', '九月': 'くがつ', '宮田大': 'みやただい', '怒髪天': 'どはつてん', '上妻宏光': 'あがつまひろみつ', '務川慧悟': 'むかわけいご', '郷古廉': 'ごうこすなお', '加羽沢美濃': 'かばさわみの', '2丁拳銃': '2ちょうけんじゅう'}
io.open('tools/artist_yomi.json', 'w', encoding='utf-8').write(json.dumps(Y, ensure_ascii=False, indent=0, sort_keys=True))
# 確かめ＝いろいろな名前を正しい読みで引く
p = 'tmp/x0101/council/test_list.py'; s = io.open(p, encoding='utf-8', newline='').read()
rep("Q('#q').value='水谷'", '''{const T=[['みとりず','見取り図'],['そりたきょうへい','反田恭平'],['かつらみやじ','桂宮治'],['やなぎやさんざ','柳家三三'],['いえいりれお','家入レオ'],['くじょうじょー','九条ジョー'],['おおぎてつろう','大北哲央'],['あまのきよつぐ','天野清継'],['おがわあき','小川'],['おおぎやすし','大萩康司'],['てらかどりょう','寺神戸亮'],['いりふねていせんぱく','入船亭扇白'],['はらだなみと','原田波人'],['たかはしゆう','高橋優'],['なかじまみゆき','中島みゆき'],['おんなとおとこ','女と男'],['じょおうばち','女王蜂'],['きみとのしなりお','君とのシナリオ'],['えきさいとなかじょう','エキサイト中條'],['ちゅうかきょうだい','中華兄弟'],['けんじつむじゅん','怪奇'],['しおのやさとる','塩谷 哲']];let g=0;for(const [y,w] of T){Q('#q').value=y;Q('#q').dispatchEvent(new Event('input'));const r=N(),k=r.some(x=>x.includes(w));g+=k;if(!k)P('× '+y+'（'+w+'）→ '+r.slice(0,3).join('、'))}P('読みで引けた '+g+'/'+T.length)}
Q('#kb').click();P('切り替え → 文字盤 '+(Q('#pad').hidden?'しまった':'出ている')+' '+Q('#q').getAttribute('inputmode')+' '+Q('#kb').textContent);Q('#kb').click();P('もどす → '+(Q('#pad').hidden?'しまった':'出ている')+' '+Q('#q').getAttribute('inputmode'));
Q('#q').value='水谷\'''')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
