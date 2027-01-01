# 見本に「マイ推しを自分に送る」と、ひとことを足す＋すちこの頼み「できることを教えて」を覚え書きに（1回だけ回す）
import io
p = 'tmp/x0101/council/mk_mock.py'; s = io.open(p, encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:50]); s = s.replace(a, b)
r("""aria-pressed="false">はずす</button></li>`).join('')+'</ul>':""", """aria-pressed="false">はずす</button></li>`).join('')+'</ul><button class="b send" data-self="1">マイ推しを自分に送る</button>':""")
r("""<div id="my"></div></div>""", """<div id="my"></div><p class="nt" style="margin-top:10px;color:#ffd3ee">会員登録なしで使えます。名前はこの携帯の中だけに残るので、しばらく来ないと消えることがあります。</p></div>""")
r(""" else if(d.copy){""", """ else if(d.self){const L=D.filter(a=>my.includes(a.n)),m='わたしのマイ推し（'+L.map(a=>a.n).join('、')+'）\\nhttps://oshinavi.jp/?my='+L.map(a=>a.num).join('-');open(`<h3>マイ推しを自分に送る</h3><p>このリンクを取っておけば、消えた時も、別の携帯でも元に戻せます。</p><p class="msg" id="mm">${E(m)}</p><a class="b go" href="https://line.me/R/share?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">LINE で送る</a><button class="b" data-copy="1">文とリンクをコピー</button><button class="b" data-try="${L.map(a=>a.num).join('-')}">消えた時に戻すのを試す</button><p class="nt">見本なので、上のリンクはまだ働きません。戻る動きは「試す」で見られます。</p>`)}
 else if(d.try){my=[];save();draw();b.textContent='消えたわ…リンクを開くと';b.disabled=true;setTimeout(()=>{my=D.filter(a=>d.try.split('-').includes(String(a.num))).map(a=>a.n);save();draw();$('dg').close();scrollTo(0,0)},1800)}
 else if(d.copy){""")
r("""<footer>マイ推しは、この携帯の中だけに残ります。発売日""", """<footer>発売日""")
io.open(p, 'w', encoding='utf-8').write(s)
q = 'tmp/x0101/council/shot_mock.py'; s = io.open(q, encoding='utf-8').read()
r('''"document.querySelector('[data-cal]').click()"}''', '''"document.querySelectorAll('.card .fav')[0].click();document.querySelectorAll('.card .fav')[4].click();document.querySelector('[data-self]').click()"}''')
io.open(q, 'w', encoding='utf-8').write(s)
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/'
io.open(M + 'feedback_tell_what_is_possible.md', 'w', encoding='utf-8').write('''---
name: feedback_tell_what_is_possible
description: すちこは「何ができるか」を知らない前提で、サイトにできること・やるといいことを聞かれる前にあたしから出す（1/1 すちこ）
metadata:
  type: feedback
---

2027-01-01 すちこ「なんで今までやってなかったんだろ　わたしはそんなことできるって思わなかったのよね　これからは、こんなことをするといいとか、できることを教えて」（マイ推し・カレンダー・友だちに送るの見本を見て）。

**Why:** すちこは作れる物の範囲を知らないので、頼みようがない。あたしが言わない限り、いい案が何か月も眠る（マイ推しは外の2人に言われて初めて出た）。
**How to apply:** 来た人が使いやすくなる機能・人が増える手を思いついたら、その日のうちに短く言う：何ができるか・お客さんがどう使うかの例1つ・手間・困る点。多くても1度に3つ、おすすめを1つ決めて。見本で触ってもらい、OK のあとサイトへ。選ぶ物差しは「新しい人が来るか・また来てくれるか」（[[project_council_0101]]）。関連 [[feedback_growth_selfdrive]]・[[feedback_tell_new_claude_features]]・[[feedback_anticipate_and_speak_up]]
''')
x = io.open(M + 'MEMORY.md', encoding='utf-8').read(); a = '> 🧰🚨🆕 [Claude Code' if '> 🧰🚨🆕 [Claude Code' in x else '🧰🚨🆕 [Claude Code'; assert x.count(a) == 1
io.open(M + 'MEMORY.md', 'w', encoding='utf-8').write(x.replace(a, '💡🚨🆕 [サイトにできること・やるといいことを、聞かれる前にあたしから出す](feedback_tell_what_is_possible.md)（1/1 すちこ）\n' + a))
y = io.open(M + 'project_council_0101.md', encoding='utf-8').read(); a = '**Why:** 検索のクリックが'; assert y.count(a) == 1
io.open(M + 'project_council_0101.md', 'w', encoding='utf-8').write(y.replace(a, '- 1/1 すちこ「オッケー」＝マイ推しに ひとこと（会員登録なし・この携帯の中だけ・しばらく来ないと消えることがある）と「マイ推しを自分に送る」（?my=番号-番号 のリンクで戻す）を足す。Safari は7日ほど来ないと記録を消す\n\n' + a)); print('ok')
