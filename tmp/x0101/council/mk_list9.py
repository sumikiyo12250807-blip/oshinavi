# ぴったりの名前を先頭に・単語を足す・予定表と覚え書きと commit の文（1回だけ回す）
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('tools/build_artist_pages.py', [("var r=rd[i],o=yo[i].indexOf(v)===0", "var r=rd[i],o=key[i]===v||yo[i]===v||(w&&pl[i]===w)||(b&&r&&r[0]===b)?-1:yo[i].indexOf(v)===0")])
s = io.open('tools/artist_words.txt', encoding='utf-8').read().rstrip('\n') + '\nbabys=べいびーず babies=べいびーず\n'; io.open('tools/artist_words.txt', 'w', encoding='utf-8').write(s)
sub('tmp/x0101/council/test_list.py', [("P(y+' → '+r.length+'組 '+r.slice(0,4).join('、'))", "{const top=[...f.contentDocument.querySelectorAll('#list li:not([hidden])')].sort((a,b)=>a.style.order-b.style.order)[0];P(y+' → '+r.length+'組・いちばん上 '+top.querySelector('a').textContent)}")])
W = 'すちこ「例えば M!LK みるく で入れた時や MILK milk m!lk どれでもヒットしなきゃダメよね」'
sub('plan.md', [('漢字1字ごとに何通りもの読みで探す に直した＝感想待ち（試し用', '漢字1字ごとに何通りもの読みで探す に直した ▶ ' + W + '→ 飾りの字・カタカナ読み・ローマ字・名前の途中の区切りでも当たる（英語の読みは tools/artist_words.txt に足せる）＝感想待ち ▶ 提案＝トップの検索窓も同じ探し方にする（いまは書いてある字のままだけ）（試し用')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('・読み違いの手直しは tools/artist_yomi.json。', '・読み違いの手直しは tools/artist_yomi.json。🆕' + W + '＝飾りの字（!→i・Λ→a…）・大文字小文字・英単語のカタカナ読み（tools/artist_words.txt に「単語=よみ」で足す）・ローマ字⇔ひらがな・名前の途中の区切りからも当てる。読めない英単語はまだある。')])
t = io.open('tmp/x0101/council/msg_list.txt', encoding='utf-8').read(); i = t.index('\n')
io.open('tmp/x0101/council/msg_list.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：アーティスト一覧＝携帯の文字盤は切り替えボタンで・漢字は何通りもの読み・英語の名前はみるく／MILK／m!lk のどれでも' + t[i:])
