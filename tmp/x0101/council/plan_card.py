# 予定表・覚え書き・commit の文を書く（1回だけ回す）
import io
def ins(p, key, new, after=False):
    s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
    L = s.split(nl); i = [k for k, x in enumerate(L) if x.startswith(key)]; assert len(i) == 1, (p, len(i))
    L.insert(i[0] + (1 if after else 0), new); io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L))
ins('plan.md', '- 📱 1/1 20:2x すちこ「あれ？', '- 💳 1/1 20:3x すちこ「そっちだけ？ 本体には入ってないの？」→ **本体（トップ）のカードにも マイ推し・友だちに送る・カレンダー を付けた**（js/oshi.js・カード→名前の番号の表 js/ev_artists.json は build_artist_pages が毎回作る・index.html は最後に読み込みの1行だけ）。写しのサイトで6公演ぶん押して動いた・画面の番人 A0 B0 C0・幅390のはみ出しなし・画像を見せた ▶ **公開は 1/2 昼 13:37 の push** → 公開後に oshinavi.jp で3つとも押して確かめ、すちこに携帯で「iPhone などのカレンダー」と LINE が開くか見てもらう（本物の携帯はまだ確かめていない）')
ins('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', '- 🆕🚨**2027-01-01 すちこ「推しナビで見るのボタン', '- 🆕2027-01-01 すちこ「そっちだけ？ 本体には入ってないの？」＝**マイ推し・友だちに送る・カレンダーはトップのカードにも付ける**（js/oshi.js が #eventList にカードが足されるたびに .card-footer の上へ足す・表 js/ev_artists.json は build_artist_pages が作る＝push の前に作り直して commit に入れる・名前のページがないカードはマイ推しを出さない・確かめ tmp/x0101/council/test_card.py）。**Why:** 「名前のページにも」と聞いて本体に付かないことが伝わっていなかった＝どの画面に付くのかを先に言う')
io.open('tmp/x0101/council/msg_card.txt', 'w', encoding='utf-8').write('''1/1 夜（commit だけ・公開は 1/2 昼の push）：トップのカードに マイ推し・友だちに送る・カレンダー を付けた

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
