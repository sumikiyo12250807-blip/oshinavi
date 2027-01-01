# 1/1 深夜 すちこの決まり（J-POP は演奏・踊り・歌／お笑いは優しさで解決するお話）を memory と plan.md に書く
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/'
P = 'C:/Users/user/oshinavi/plan.md'
RULE = '''## 🆕🚨🚨 2027-01-01 深夜 2本の形を分ける（1/6 発売の分から・しばらくこれで）＝これが最新
すちこ「JPOPの方の動画なんだけど、ストーリーじゃなく、前までやってたみたいにいろんなジャンルの曲に合わせたファッションの姐さんが演奏したり踊ったり歌ったりする動画に戻してほしい　お笑いだけはストーリーにするの　今やってるみたいに　奇想天外でハッピーエンド　毎回優しさで解決するようなお話よ　歌詞ひとのに優しさを入れてほしい　しばらくこれでやってみる」
- **J-POP＝お話なし**。曲のジャンルを毎回変え、そのジャンルに合う服のねえさんたちが、演奏する・踊る・歌う。背景もそのジャンルの土地や舞台に。前に通った形＝12/4 K-POP の振り付け・12/9 ハワイのフラ・12/11 ブルーグラスと冬のスケート（[[feedback_video_propose_new_ideas]]）・12/2 ロックバンド。紙芝居の場面の絵は使わない
- J-POP で先に見せる物＝お話のかわりに「曲のジャンル・服・誰が何をするか（楽器／振り付け）・背景」→ OK → 見本の絵1枚 → OK → 残りのコマ
- **お笑い＝お話のまま**。毎回 ①奇想天外 ②ハッピーエンド ③**困りごとが誰かの優しさで解決する**（力・罰・勝ち負けで終わらせない）
- **歌詞に優しさを入れる**（「歌詞ひとのに」は打ち間違いに見える＝あたしは2本とも「歌詞にも」と読んだ）。お笑いはお話の優しさ、J-POP は聞く人への優しい言葉で。風流に書く決まりはそのまま [[feedback-lyrics-poetic-not-describing]]
- 顔・頭身・あごの水色・直近2〜3本と動きを変える決まりは、どちらも今までどおり
- 1/5 発売の2本は予約済み＝作り直さない

'''
def ins(path, marker, text):
    s = io.open(path, encoding='utf-8', newline='').read()
    assert s.count(marker) == 1, (path, s.count(marker))
    if text.split('\n')[0] in s: print('もうある', path); return
    nl = '\r\n' if '\r\n' in s else '\n'
    new = s.replace(marker, text.replace('\n', nl) + marker)
    with io.open(path, 'w', encoding='utf-8', newline='') as f: f.write(new)
    print('書いた', path, len(new) - len(s))
ins(M + 'feedback_anesan_video_rules.md', '## 🆕🚨 12/31 お話の主役は大きく', RULE)
ins(M + 'feedback_lyrics_poetic_not_describing.md', '2026-12-31 昼前、1/4 のお笑いの歌詞',
    '🆕🚨 2027-01-01 深夜 すちこ「優しさを入れてほしい」＝**歌詞に毎回 優しさの言葉を入れる**。お笑い＝お話（優しさで解決・ハッピーエンド）に合わせて／J-POP＝お話はなし（演奏・踊り・歌の動画に戻す）＝筋を歌わず、聞く人への優しい語りかけで。くわしくは [[feedback_anesan_video_rules]] の先頭。\n\n')
ins(M + 'feedback_video_plan_ok_first.md', '2026-12-18 すちこ「動画を作る時なんだけど',
    '🆕🚨 2027-01-01 深夜〜 **J-POP はお話なし**＝見せるのは「曲のジャンル・服・動き（楽器／振り付け）・背景」。お笑いは今までどおりお話を見せる（優しさで解決・ハッピーエンド）。[[feedback_anesan_video_rules]] の先頭。\n\n')
ins(M + 'MEMORY.md', '- 🎬🚨🆕 [動画は1日まとめ2本',
    '- 🎬🚨🚨🆕 [1/6 発売の分から J-POP＝お話なし・曲のジャンルに合う服で演奏／踊り／歌、お笑い＝奇想天外で優しさで解決するお話・歌詞にも優しさ](feedback_anesan_video_rules.md)（1/1 深夜 すちこ）\n')
ins(P, '- 🌙 ✅ 1/1 23:4x 見回り',
    '- 🎬🚨 1/1 深夜 すちこの決定（しばらく）＝**1/6 発売の分から J-POP はお話なし＝曲のジャンルに合う服のねえさんが演奏・踊り・歌／お笑いはお話（奇想天外・ハッピーエンド・優しさで解決）／歌詞に優しさ**（memory feedback_anesan_video_rules の先頭）。1/5 の2本は予約済み＝そのまま。朝 5:23 の歌詞と一緒に J-POP の「ジャンル・服・動き・背景」を見せる\n')
