# 全角の／でも名前を区切る・予定表と覚え書きと commit の文（1回だけ回す）
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('tools/build_artist_pages.py', [("t.split(/[\\s・･「『【〔［（(\\/、,&＆:：]+/)", "t.split(/[\\s・･「『【〔［（(\\/／、，,&＆:：|｜]+/)")])
s = io.open('tmp/x0101/council/test_top.py', encoding='utf-8').read()
s = s.replace("const r=C();P((w&&!r.some(x=>x.includes(w))?", "const r=C();P((w&&!r.some(x=>x.includes(w))&&!S().includes(w)?")
a = s.index("for(const [v,w] of ["); b = s.index("const t0=performance", a)
s = s[:a] + "for(const [v,w] of [['みるく','M!LK'],['みとりず','見取り図'],['mitorizu','見取り図'],['くろゆめ','黒夢'],['さんゆうていうたるべえ',''],['にしかわきよし','西川きよし'],['ばら',''],['ロック',''],['東京',''],['zzzzqq','']]){" + s[b:]
io.open('tmp/x0101/council/test_top.py', 'w', encoding='utf-8').write(s)
sub('plan.md', [('▶ 提案＝トップの検索窓も同じ探し方にする（いまは書いてある字のままだけ）', '▶ すちこ「いいと思う👍」「直してちょうだい」＝**トップの検索窓も同じ探し方にした**（js/find.js・手で打った時は足して出す・リンク ?q= は書いてある字で当たらない時だけ・候補は名前そのものを先頭に・並び順は変えていない）')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('・読めない英単語はまだある。' if False else '読めない英単語はまだある。', '読めない英単語はまだある。同夜「いいと思う👍」「直してちょうだい」＝トップの検索窓も同じ（js/find.js を build_artist_pages が毎回作る・探し方の部品は PAD_JS から切り出し・index.html の setFindTest）。確かめ tmp/x0101/council/test_top.py。')])
io.open('tmp/x0101/council/msg_top.txt', 'w', encoding='utf-8').write('''1/1 夜（commit だけ・公開は 1/2 昼の push）：トップの検索窓も 読み・ローマ字・飾りの字（みるく＝M!LK・みとりず＝見取り図）で当たるように

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
