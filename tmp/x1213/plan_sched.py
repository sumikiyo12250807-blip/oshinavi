# -*- coding: utf-8 -*-
# plan.md の 18:47 の行を「予約した」に書き換える
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
key = '- ⏳ 18:47 予約の照合（12/13）＝'
i = s.index(key)
j = s.index('\n', i)
line = ('- ✅ 18:47 予約の照合（12/13）＝19:0x すちこ「XOK」→（「待って」＝すちこが SNS の予約中）→「おわったわ」→ 19:08〜19:13 に4本を予約'
        '（19:31 スポーツ・舞台／19:46 お笑い＋動画 oshinavi_1214_owarai_matome_x／20:01 J-POP＋動画 matome1214x／20:16 主役 仙台89ERS）'
        '・予約一覧で4本の時刻と文の頭を照合・指紋は貼る前と後で一致 ▶ 🚨1本目はトーストが出ず予約一覧に無かった（すぐ投稿もされていない）＝入れ直して通った（トーストが空なら一覧で確かめてから入れ直す）・タブは閉じた')
s = s[:i] + line + s[j:].lstrip('\n').join(['\n', '']) if False else s[:i] + line + s[j:]
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
