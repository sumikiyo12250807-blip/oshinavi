# プライバシーの説明に「マイ推し」を足す・記録（1回だけ回す）
import io
p = 'privacy.html'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; a = '  <h2>2. 広告・アフィリエイトについて</h2>'; assert s.count(a) == 1 and 'マイ推し' not in s
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, '  <p>「マイ推し」に入れた名前は、お使いの端末のブラウザの中にだけ保存されます。当サイトがその一覧を預かったり、集めたりすることはありません。「はずす」を押すか、ブラウザのサイトデータを消すと消えます。</p>' + nl + nl + a))
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; a = '- 💡 1/1 19:28 すちこ「オッケー'; assert s.count(a) == 1 and '「付けて」＝' not in s
i = s.index(a); s = s[:i] + '- ♥ 1/1 19:3x すちこ「付けて」＝名前のページに マイ推し・友だちに送る を付けた（js/oshi.js・build_artist_pages が全部のページに読ませる・一覧は my.html・トップの「アーティスト一覧から探す」の上に入口・privacy.html にひとこと）▶ **19:45 の push の前の作り直し（build_ai_page）で名前のページに入る**→ 公開後に oshinavi.jp/artist/36386.html と my.html を開いて確かめる ▶ カレンダーと時刻順の表はまだ見本だけ ▶ すちこは OSHINAVI をホーム画面に置いている（サロンボードも）「知ってる人は結構いると思うよ」＝案内は説明でなくひとこと' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'; t = io.open(m, encoding='utf-8').read(); a = '- 🆕🚨**2027-01-01 すちこ「推しナビで見るの'; assert t.count(a) == 1
io.open(m, 'w', encoding='utf-8').write(t.replace(a, '- 🆕2027-01-01 すちこ「付けて」＝全部の名前のページに「マイ推しに入れる」「友だちに送る」（js/oshi.js・my.html が各ページの p.pre を読んで一覧にする＝**p.pre と h1「◯◯ のチケット発売日」の形を変えたら oshi.js も直す**・テスト tmp/x0101/council/test_oshi.py）。番号は tools/artist_pages.json のまま変えない（お客さんの携帯に残っている）\n' + a))
io.open('tmp/x0101/council/msg8.txt', 'w', encoding='utf-8').write('1/1（commit だけ）：名前のページに マイ推し・友だちに送る（js/oshi.js・my.html・トップの入口・プライバシーの説明）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
