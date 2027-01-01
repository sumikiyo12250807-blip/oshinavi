# 記事別の集計（1/1）：出した本数を数えて、読んだ数字と一緒に残す＋plan.md（1回だけ回す）
import io, json, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
A = json.load(io.open('tools/pickup_articles.json', encoding='utf-8'))['articles']
n = sum('2026-12-04' <= a.get('added', '') <= '2026-12-31' for a in A); live = sum(not a.get('down') for a in A)
linked = sum('pickup/' in io.open(f, encoding='utf-8').read() for f in glob.glob('artist/1*0.html')); print('28日に出した記事', n, '/ 台帳', len(A), '/ いま載せている', live, '/ 名前のページ（番号が1で始まり0で終わる分）のうち記事へのリンクあり', linked)
io.open('tmp/x0101/council/article_numbers_0101.md', 'w', encoding='utf-8').write(f'''# 記事の数字（2026-12-04〜12-31 の28日・1/1 19:08 に画面で読んだ）
- 出した記事（台帳の added がこの28日）：{n}本・いま載せている {live}本
- Google 検索から記事（/pickup/）：クリック 0・表示 58・平均の順位 13.2（全体は クリック 795・表示 2.76万／名前のページ /artist/ は クリック 766・表示 2.31万）
- 見られた回数（アナリティクス）：記事 55回・41人（うち記事の一覧 /pickup/ が 16回・12人）＝全体の 1.77%／名前のページなど artist を含む 2,087回・1,295人＝67.28%
  - いちばん見られた記事：achaco 4回・odawara 4回・yuming 3回・fukuoka2702 3回・lindberg2027 3回
  - artist/972.html の 217回は1人で見ている＝名前のページの回数は多めに出ている（人数で比べる）・自分たちの分が混ざっているかは分けていない
- 見ていないもの：記事から売り場へのクリック・記事が Google に登録されているか
''')
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; a = '- ✅ 1/1 19時ごろ すちこ「1作って'; assert s.count(a) == 1 and 'article_numbers_0101' not in s
i = s.index(a); s = s[:i] + f'- 📊 1/1 19:08 ⑤記事別の集計＝28日で{n}本出して 検索のクリック0・見られた55回（41人）／名前のページは検索のクリック766（tmp/x0101/council/article_numbers_0101.md）→ ❓夜に聞く：記事を1日3本→1本にして、名前のページから記事へつなぐか' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x0101/council/msg6.txt', 'w', encoding='utf-8').write('1/1（commit だけ）：マイ推し・カレンダー・友だちに送る・時刻順の表の見本／X をその人のページへつなぐ決まりと道具／記事別の集計\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
