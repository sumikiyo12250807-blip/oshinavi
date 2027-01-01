# 英語の名前＝飾りの字・カタカナ読み・ローマ字のどれでも当たる／名前の途中の区切りからも当たる（1回だけ回す）
import io, sys
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
rep('def build(today):\n', r'''def _roma():
    """ローマ字→ひらがな（濁点なし・小さい字は大きく＝検索の形）"""
    V = "aiueo"
    R = dict(zip(V, "あいうえお"))
    for cs, row in (("k g c q", "かきくけこ"), ("s z", "さしすせそ"), ("t d", "たちつてと"), ("n", "なにぬねの"), ("h b p", "はひふへほ"), ("m", "まみむめも"), ("r l", "らりるれろ")):
        for c in cs.split():
            for v, k in zip(V, row):
                R[c + v] = k
            for v, k in zip("auo", "やゆよ"):
                R[c + "y" + v] = row[1] + k
    R.update({"ci": "し", "ce": "せ", "ya": "や", "yu": "ゆ", "yo": "よ", "wa": "わ", "wo": "お", "shi": "し", "chi": "ち", "tsu": "つ", "fu": "ふ", "ji": "し", "fa": "ふあ", "fi": "ふい", "fe": "ふえ", "fo": "ふお", "va": "うあ", "vi": "うい", "vu": "う", "ve": "うえ", "vo": "うお"})
    for c, k in (("sh", "し"), ("ch", "ち"), ("j", "し")):
        R.update({c + "a": k + "や", c + "u": k + "ゆ", c + "o": k + "よ", c + "e": k + "え"})
    return R


ROMA = _roma()
LEET = str.maketrans({"!": "i", "@": "a", "$": "s", "0": "o", "1": "i", "3": "e", "4": "a", "λ": "a", "∀": "a", "я": "r", "ø": "o", "σ": "e", "¥": "y", "*": ""})
_LET = dict(zip("abcdefghijklmnopqrstuvwxyz", "えい ひい しい ていい いい えふ しい えいち あい しえい けい える えむ えぬ おお ひい きゆう あある えす ていい ゆう ふい たふりゆう えつくす わい せつと".split()))
_WORDS = None


def roma_kana(w):
    """ローマ字として全部読めた時だけ（osage→おさけ）。読めなければ None"""
    o, i = "", 0
    while i < len(w):
        for n in (3, 2, 1):
            if w[i:i + n] in ROMA:
                o += ROMA[w[i:i + n]]
                i += n
                break
        else:
            if w[i] == "n":
                o += "ん"
            elif i + 1 < len(w) and w[i] == w[i + 1]:
                o += "つ"
            else:
                return None
            i += 1
    return o


def latin_yomi(nm):
    """🆕2027-01-01 すちこ「みるく MILK milk m!lk どれでもヒットしなきゃダメよね」＝英字の名前の読み（単語ごとに空白で区切る・読めない単語は英字のまま）。単語の読みは tools/artist_words.txt"""
    global _WORDS
    f = lambda y: unicodedata.normalize("NFD", y).replace("\u3099", "").replace("\u309a", "").replace("ー", "").translate(str.maketrans("ぁぃぅぇぉっゃゅょゎ", "あいうえおつやゆよわ"))
    if _WORDS is None:
        t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_words.txt"), encoding="utf-8").read()
        _WORDS = {a: f(b) for a, b in re.findall(r"^([a-z]+)=(\S+)|(?<=\s)([a-z]+)=(\S+)", t, re.M) for a, b in [(a, b)] if a}
        _WORDS.update({a: f(b) for a, b in re.findall(r"(?:^|\s)([a-z]+)=([ぁ-んー]+)", t)})
    t = unicodedata.normalize("NFKC", nm).lower()
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"(?<=[a-zλ])[!@$0134λ∀яøσ¥*](?=[a-zλ])|[λ∀яøσ]", lambda m: m[0].translate(LEET), "".join(c for c in t if not "\u0300" <= c <= "\u036f"))
    out = []
    for w in re.findall(r"[a-z]+|[^a-z\s]+", t):
        if not re.match(r"[a-z]", w):
            w = re.sub(r"[^\w]", "", w)
            if w:
                out.append(w)
            continue
        y = _WORDS.get(w)
        if not y:   # つながった言葉を単語に分ける（bigmama→big mama）
            best = {0: ""}
            for i in range(len(w)):
                if i in best:
                    for j in range(i + 2, len(w) + 1):
                        if w[i:j] in _WORDS and (j - i >= 3) and j not in best:
                            best[j] = best[i] + _WORDS[w[i:j]]
            y = best.get(len(w))
        y = y or roma_kana(w) or ("".join(_LET[c] for c in w) if len(w) <= 3 else w)
        out.append(y)
    return " ".join(out)


def build(today):
''')
rep('''            y = f' data-y="{esc(y)}"' if re.search(r"[一-鿿㐀-䶿々〆]", nm) else ""
''', '''            y = f' data-y="{esc(y)}"' if re.search(r"[一-鿿㐀-䶿々〆]", nm) else ""
            if re.search(r"[A-Za-zΛλЯ∀ØΣ]", unicodedata.normalize("NFKC", nm)):
                y += f' data-r="{esc(latin_yomi(nm))}"'
''')
rep('separators=(",", ":")) + ";</script>")\n    o.append(PAD_JS)', 'separators=(",", ":")) + ",RO=" + json.dumps(ROMA, ensure_ascii=False, separators=(",", ":")) + ";</script>")\n    o.append(PAD_JS)')
rep("var key=li.map(function(x){return n(x.querySelector('a').textContent)})", '''var LT={'!':'i','@':'a','$':'s','0':'o','1':'i','3':'e','4':'a','λ':'a','∀':'a','я':'r','ø':'o','σ':'e','¥':'y'};
/* 飾りの字（m!lk）をふつうの字に・残った記号は外す */
function plain(s){return s.replace(/[!@$0134λ∀яøσ¥]/g,function(c,i,t){var z=/[a-zλ]/;return /[λ∀яøσ]/.test(c)||(z.test(t.charAt(i-1))&&z.test(t.charAt(i+1)))?LT[c]:c}).replace(/[^a-z0-9ぁ-んー一-鿿㐀-䶿々]/g,'')}
function roma(w){var o='',i=0,k,f;while(i<w.length){f=false;for(k=3;k&&!f;k--)if(RO[w.substr(i,k)]&&w.substr(i,k).length===k){o+=RO[w.substr(i,k)];i+=k;f=true}
if(!f){if(w[i]==='n')o+='ん';else if(w[i]===w[i+1])o+='つ';else if(i>1&&i===w.length-1)return o;else return '';i++}}return o}
var parts=li.map(function(x){return x.querySelector('a').textContent.split(/[\\s・･「『【〔［（(\\/、&＆]+/).map(n).filter(Boolean)}),key=parts.map(function(a){return a.join('')}),pl=key.map(plain),
st=parts.map(function(a){var p=0,o=[];a.forEach(function(t){p+=t.length;o.push(p)});o.pop();return o}),
rd=li.map(function(x){var r=x.getAttribute('data-r');if(!r)return null;r=r.split(' ');return r.map(function(_,i){return r.slice(i).join('').replace(/ー/g,'')})})''')
rep("li.forEach(function(x,i){var o=yo[i].indexOf(v)===0||key[i].indexOf(v)===0?1:!pad&&key[i].indexOf(v)>=0?2:any(key[i],0,v)?3:0;", '''var w=plain(v),b=v.replace(/ー/g,''),ro=/^[a-z]{2,}$/.test(v)?roma(v):'';
li.forEach(function(x,i){var r=rd[i],o=yo[i].indexOf(v)===0||key[i].indexOf(v)===0||(w&&pl[i].indexOf(w)===0)||(b&&r&&r[0].indexOf(b)===0)?1:!pad&&(key[i].indexOf(v)>=0||(w.length>1&&pl[i].indexOf(w)>=0))?2:any(key[i],0,v)||(ro&&(yo[i].indexOf(ro)===0||any(key[i],0,ro)))?3:
v.length>1&&(st[i].some(function(p){return any(key[i],p,v)})||(b&&r&&r.some(function(t){return t.indexOf(b)===0})))?4:0;''')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
p = 'tmp/x0101/council/test_list.py'; s = io.open(p, encoding='utf-8', newline='').read()
rep("P('読みで引けた '", '''const g1=g;g=0;const E=[['みるく','M!LK'],['MILK','M!LK'],['milk','M!LK'],['m!lk','M!LK'],['M!LK','M!LK'],['ＭＩＬＫ','M!LK'],['ミルク','M!LK'],['ビッグママ','BIGMAMA'],['びっぐまま','BIGMAMA'],['みーしゃ','MISIA'],['すきゃんだる','SCANDAL'],['すみか','sumika'],['りんどばーぐ','LINDBERG'],['おれんじれんじ','ORANGE RANGE'],['じゅーすじゅーす','Juice=Juice'],['すーぱーがーるず','SUPER☆GiRLS'],['ふるーつじっぱー','FRUITS ZIPPER'],['えぬえむびー','NMB48'],['ふらんぷーる','flumpool'],['のんすたいる','NON STYLE'],['もんきーべいびーず','FUNKY MONKEY'],['lambda','LΛMBDA'],['yakin','Y∀KiN'],['pizza','P!ZZA'],['mitorizu','見取り図'],['kuroyume','黒夢'],['mizutani','水谷豊'],['いしい','さや香 石井'],['さんじゅうし','三銃士'],['こもり','小森']];for(const [y,w] of E){Q('#q').value=y;Q('#q').dispatchEvent(new Event('input'));const r=N(),k=r.some(x=>x.includes(w));g+=k;if(!k)P('× '+y+'（'+w+'）→ '+r.slice(0,3).join('、'));else if(w==='M!LK')P(y+' → '+r.length+'組 '+r.slice(0,4).join('、'))}P('英語・区切り '+g+'/'+E.length);g=g1;
const t0=performance.now();Q('#q').value='み';Q('#q').dispatchEvent(new Event('input'));P('1回の早さ '+Math.round(performance.now()-t0)+'ミリ秒');P('読みで引けた \'''')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
