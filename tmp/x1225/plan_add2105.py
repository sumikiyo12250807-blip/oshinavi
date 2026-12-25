# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('\n') + 1
t = '- ✅🎬 21:0x 12/29 発売のまとめ動画2本＝お笑い「こたつの海」もすちこ OK →本番まで完了・コマを見て確かめ済み。動画と表紙＝Downloads/oshinavi_1229_*・インスタ用 39（J-POP）・40（お笑い）・文＝https://claude.ai/artifact/P92ZpuQ1pWaRR1Z12wv77a（独立の確かめ済み・3か所直し）▶ 残り＝すちこが手で上げる（12/26 の 20:47 に声かけ）'
s = s[:i] + t + nl + s[i:]
with io.open('plan.md', 'w', encoding='utf-8', newline='') as f:
    f.write(s)
with io.open('tmp/x1225/vid/motion1229.md', 'a', encoding='utf-8') as f:
    f.write('\n- 12/25 20:56 お笑い「こたつの海」本番 65.0秒・44.9MB（_x 10.3MB）。すちこ OK（20:49ごろ）。24コマを見て、絵・字幕・発売の一覧に欠けなし。\n')
