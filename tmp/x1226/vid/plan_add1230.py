# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1226/vid/'
p = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in p else '\n'
L = p.split(nl)
assert '12/30(水)発売まとめ2本' not in p
i = next(k for k, x in enumerate(L) if x.startswith('- 🌅 12/26 05:20 朝の報告'))
L[i:i] = [
 '- 🎵📌 **いまの歌詞＝12/30(水)発売まとめ2本** tmp/x1226/vid/suno_owarai_1230j.txt・suno_jpop_1230j.txt（作り方 mk_lyrics1230.py）▶ お笑い 8組（10時＝ロングコートダディ・コットン 東京・ドンデコルテ 宮城ほか・チョコレートプラネット 東京・マヂカルラブリー 埼玉・エバース・ヘンダーソン 静岡／12時＝ママタルト 東京）／J-POP・ロック・アイドル 6組（NMB48 大阪 10時・FEST VAINQUEUR 大阪ほか 12時・INUWASI 東京 20時・NOB FROM CURIO 大阪 21時・ツヅリカ 東京 21:30・CODE:XIII 東京 22時）▶ 登録と突き合わせ 食い違い0（lyrics1230_check.txt）▶ 読み・外した名前＝readings_check1230.md ▶ 案のページ https://claude.ai/artifact/8QhcL5bjXJBSD1KNfFGYHx （お笑い「押し入れに住んでいた去年」／J-POP「影の冬休み」）＝❓すちこの OK 待ち → 曲（候補＝お笑い スカ 男性／J-POP 80年代ふうシンセポップ 女性）→ 姐さんの見本1枚ずつ（あごの水色はうっすら）→ OK → 残りの絵 ▶ 🚨 Suno のダウンロード残り2＝この2曲でちょうど使い切る（12/28 に戻る）',
 '- ⚠️ 歌詞のうち 72703・72715・72688・72690 はまだ新着＝朝の振り分けのあと、動画の前に python -X utf8 tmp/x1226/vid/mk_lyrics1230.py をもう一度回して食い違い0を見る',
]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(nl.join(L))
M = D + 'msg_lyrics1230.txt'
io.open(M, 'w', encoding='utf-8').write(
 '12/26 朝（commit だけ）：12/30 発売のまとめ2本の歌詞と案（登録と突き合わせ 食い違い0）・plan.md・今日の目覚ましの表\n\n'
 'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
fs = [D + f for f in os.listdir(D) if f.endswith(('.py', '.txt', '.md', '.html')) or f.startswith(('rows1230', 'readings'))]
fs.append('.claude/state/alarms_20261226.txt')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M] + fs)
print(r.returncode); print(io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-600:])
print(subprocess.run(['git', 'show', '--stat', '--format=%h %ad', 'HEAD'], capture_output=True, text=True, encoding='utf-8').stdout[-1500:])
