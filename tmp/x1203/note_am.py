# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
io.open('plan.md', 'a', encoding='utf-8').write(
    '\n## 12/3（木）朝\n'
    '- ✅ 朝の push 43f8749（06:25・公開の最終更新 12/3 06:17 を 06:28 に確かめた）＝夜通しの分・期限切れ 223件の削除・昨日発売のぴあの締切・e+ の締切・新着の吉本の直し\n'
    '- ✅ 振り分け 190件（ぴあ 133・TicketDive 41・吉本 16）commit だけ＝夜の push に乗る／新着の残り 299（札なし 135・番人に出た分）\n'
    '- ✅ 12/7 発売のまとめの歌詞 https://claude.ai/artifact/YKxE1tL4k6kHFEZzyWHt9i （今朝 05:23 のアラームが無く遅れた＝すちこ「システム作ってね」→ alarm_guard に 05:23 と 6:30 の見張り・手順書と memory に「翌朝の歌詞は朝のアラーム一式と一緒に」）\n'
    '- ⏳ CoRich＝すちこがパソコンで `! python tmp/x1202/collect/corich_go.py`（重さは公開版なら問題なし）\n')
print('ok')
