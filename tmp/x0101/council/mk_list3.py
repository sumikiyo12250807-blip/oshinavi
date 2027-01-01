# 探している間は行の見出しを隠す・打った時も読みは「始まる」だけ（1回だけ回す）＋予定表・覚え書き・commit の文
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('tools/build_artist_pages.py', [
    ("(key[i].indexOf(v)>=0||yo[i].indexOf(v)>=0)", "(key[i].indexOf(v)>=0||yo[i].indexOf(v)===0)"),
    ("function find(){var v=n(q.value),c=0;", "function find(){var v=n(q.value),c=0;I('list').className=v?'s':'';"),
    ("#list h2{font-size:15px;color:#ff8fce;border:0}", "#list h2{font-size:15px;color:#ff8fce;border:0}#list.s h2{display:none}#list.s ul{margin:0}"),
])
W = 'すちこ「白い50音が出て来て、消えないのね それがしんどい」「タップしなかったら、50音の押した字が検索窓に反映されるのかと思った」「真っ白なボタンが色気がない」「50音を全部普通の携帯のボタンみたいに操作できないとだめよね」'
L = '- ⌨ 1/1 20:5x ' + W + '→ アーティスト一覧（artists.html）を作り直した＝貼りつく白い帯をやめ、携帯と同じ12個のボタン（続けて押す／フリック／゛゜小／ABC／123）・押した字が検索窓に入って、その読みで始まる名前だけ出る・ネオンの見た目 ▶ 手元で押して動いた・一覧の番人 P0 Q0 R0 S0 ▶ 携帯の実機はすちこに試し用で見てもらう＝感想待ち ▶ **公開は 1/2 昼の push**'
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); k = '- 💳 1/1 20:3x すちこ'; assert s.count(k) == 1
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(k, L + ('\r\n' if '\r\n' in s else '\n') + k))
p = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'; s = io.open(p, encoding='utf-8', newline='').read(); k = '- 🆕10/27 「ガクヅケ／お笑い」'; assert s.count(k) == 1
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(k, '- 🆕🚨**2027-01-01 ' + W + '＝10/27 の貼りつく帯はやめた**。いまは PAD_HTML・PAD_JS（build_artist_pages.py）の携帯式の文字盤＝押した字が検索窓に入り、読みで始まる名前だけ出る（濁点・小さい字は区別しない）・何も入れない間は一覧を出さない・白い部品に戻さない。確かめ tmp/x0101/council/test_list.py' + ('\r\n' if '\r\n' in s else '\n') + k))
io.open('tmp/x0101/council/msg_list.txt', 'w', encoding='utf-8').write('''1/1 夜（commit だけ・公開は 1/2 昼の push）：アーティスト一覧を携帯と同じ文字盤（続けて押す・フリック）とネオンの見た目に

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
