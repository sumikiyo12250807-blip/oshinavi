# 一覧の色＝トップと同じトリプルネオン（並びと動きは変えない・1回だけ回す）
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
a = s.index('PAD_HTML = """<style>') + len('PAD_HTML = """'); b = s.index('<div id="pad" hidden>')
CUT = 'clip-path:polygon(16px 0,100% 0,100% calc(100% - 16px),calc(100% - 16px) 100%,0 100%,0 16px)'
s = s[:a] + r'''<style>:root{--p:#ff2fb4;--c:#19e6ff;--g:#4dff2e}   /* 2027-01-01 すちこ「サイバーパンクの色だよ」＝トップと同じ3色・地は黒・上にネオン街の絵 */
body{position:relative;background:#03050b;color:#fff}body::before{content:'';position:absolute;left:0;right:0;top:0;height:620px;z-index:-1;background:linear-gradient(180deg,rgba(3,5,11,.25),rgba(3,5,11,.5) 45%,#03050b 96%),url(img/neon_street2.webp) 43% 0/max(100%,570px) auto no-repeat}
body::after{content:'';position:fixed;inset:0;pointer-events:none;z-index:9;border:2px solid transparent;border-image:linear-gradient(180deg,var(--p),var(--c) 50%,var(--g)) 1}
a{color:var(--c)}.note{color:#fff;font-weight:700;text-shadow:0 0 4px #000,0 0 8px #000}h1{font-size:25px;font-weight:900;text-shadow:0 2px 2px #000,0 0 10px var(--p),0 0 22px var(--p),0 0 34px var(--c)}
#q{display:block;width:100%;max-width:440px;margin:12px auto;box-sizing:border-box;font-size:20px;font-weight:900;padding:13px 16px;border:2px solid var(--c);border-radius:8px;background:rgba(2,4,10,.9);color:#fff;box-shadow:0 0 6px var(--c),0 0 18px rgba(25,230,255,.7),inset 0 0 12px rgba(25,230,255,.3);outline:none;-webkit-appearance:none}
#q::placeholder{color:#9eefff;font-weight:bold;font-size:16px}#q:focus{border-color:var(--p);box-shadow:0 0 6px var(--p),0 0 20px rgba(255,47,180,.8)}
#pad{position:relative;max-width:440px;margin:16px auto;padding:14px 12px;box-sizing:border-box;background:linear-gradient(rgba(2,3,9,.88),rgba(2,3,9,.88)) padding-box,linear-gradient(135deg,var(--p),var(--c) 50%,var(--g)) border-box;border:2px solid transparent;border-radius:10px;box-shadow:-5px -5px 20px -5px var(--p),5px 5px 20px -5px var(--g),0 0 14px -2px var(--c)}
#pad::before{content:'';position:absolute;left:20px;top:-6px;width:120px;height:9px;background:linear-gradient(90deg,var(--p) 0 92px,transparent 92px 98px,var(--g) 98px);transform:skewX(-35deg)}
#pad[hidden],#up[hidden]{display:none}.pk{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}
#pad button{--k:var(--p);position:relative;min-width:0;height:54px;padding:0;border:2px solid var(--k);border-radius:8px;background:#03050b;color:#fff;font-size:25px;font-weight:900;text-shadow:0 0 5px var(--k),0 0 12px var(--k),0 0 20px var(--k);touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;box-shadow:0 0 5px var(--k),0 0 13px -1px var(--k),inset 0 0 12px -2px var(--k)}
#pad button:nth-child(4n+2){--k:var(--c)}#pad button:nth-child(4n+3){--k:var(--g)}
#pad button.f{font-size:13px;line-height:1.25;color:#03050b;text-shadow:none;background:var(--k);box-shadow:0 0 6px var(--k),0 0 16px -1px var(--k),inset 0 2px 0 rgba(255,255,255,.55)}#pad #bs,#pad #cl{--k:var(--p)}#pad #sw,#pad #nx{--k:var(--c)}#pad #dk,#pad #sp,#pad #go{--k:var(--g)}
#pad button.dn{transform:translateY(3px);background:#fff;color:#03050b;text-shadow:none;box-shadow:0 0 12px #fff,0 0 28px var(--k)}
#pop{position:absolute;z-index:3;width:66px;height:62px;margin:-68px 0 0 -33px;border-radius:8px;background:#03050b;border:2px solid #fff;box-sizing:border-box;color:#fff;font-size:34px;font-weight:900;line-height:58px;text-align:center;text-shadow:0 0 8px var(--p),0 0 18px var(--p);box-shadow:0 0 10px var(--p),0 0 26px var(--c);pointer-events:none}#pop[hidden]{display:none}
#hit{max-width:440px;margin:10px auto;color:var(--g);font-weight:900;text-shadow:0 0 8px rgba(77,255,46,.7)}#list{max-width:440px;margin:0 auto}#list ul{list-style:none;padding:0}#list li{--k:var(--p);margin:10px 0;color:var(--k);font-size:13px;font-weight:bold;border:1.5px solid var(--k);border-radius:8px;background:#05070f;box-shadow:0 0 9px -1px var(--k);padding-right:12px;display:flex;align-items:center;justify-content:space-between}#list li:nth-child(3n+2){--k:var(--c)}#list li:nth-child(3n){--k:var(--g)}#list li[hidden]{display:none}
#list li a{flex:1;padding:12px 14px;color:#fff;font-size:16px;font-weight:900;text-decoration:none}#list li:active{transform:translateY(3px)}#list h2{font-size:15px;color:#ff8ad6;border:0}#list.s h2{display:none}#list.s ul{margin:0}
#up{position:fixed;right:14px;bottom:18px;width:50px;height:50px;border-radius:50%;border:2px solid var(--c);background:#03050b;color:#fff;font-size:20px;box-shadow:0 0 14px var(--c)}</style>
''' + s[b:]
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
sub('tmp/x0101/council/test_list.py', [("os.makedirs(S)\n", "os.makedirs(S + 'img'); shutil.copy('img/neon_street2.webp', S + 'img/')\n")])
sub('tmp/x0101/council/mk_listtry.py', [("os.makedirs(D, exist_ok=True)\n", "os.makedirs(D + 'img', exist_ok=True); shutil.copy('img/neon_street2.webp', D + 'img/')\n"), ("import io, sys, os\n", "import io, sys, os, shutil\n")])
sub('plan.md', [('携帯の実機はすちこに試し用で見てもらう＝感想待ち', 'すちこ「色合いが嫌だ サイバーパンクの色だよ」「ボタンの並びや使い心地はいいわ」＝並びはそのまま・色をトップと同じトリプルネオンに直した＝色の感想待ち（試し用 https://claude.ai/artifact/MpUHfXsFANx5nNVvkZ8NDR ）')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('・白い部品に戻さない。', '・白い部品に戻さない。並びと使い心地は「いいわ」。紺とえんじの沈んだ色は「色合いが嫌だ サイバーパンクの色だよ」＝黒地に #ff2fb4・#19e6ff・#4dff2e を光らせる（[[project-triple-neon-design]]）。')])
t = io.open('tmp/x0101/council/msg_list.txt', encoding='utf-8').read(); i = t.index('\n')
io.open('tmp/x0101/council/msg_list.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：アーティスト一覧の色をトップと同じトリプルネオンに' + t[i:])
