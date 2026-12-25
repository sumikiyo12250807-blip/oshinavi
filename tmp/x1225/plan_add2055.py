# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('\n') + 1
add = [
    '- ✅📱 20:5x 12/28 発売のまとめ動画2本＝すちこ「これはもう出したわ」＝もう声をかけない（12/27 の分は聞いていない）',
    '- 🎬 20:4x お笑い「こたつの海」の試し動画と 12/29 の表紙2枚（Downloads/oshinavi_1229_*_thumb.jpg）を送った ▶ ❓本番の書き出しの OK 待ち（OK なら render1229.py o full）▶ SNS の文の下書き＝tmp/x1225/vid/sns_1229.txt（独立の確かめ中）→ 直して確認ページ・インスタ用 39・40',
    '- 🏪 福引きは 1〜5等の順に直して送った（5等の本数は聞いていない＝空けてある）',
]
s = s[:i] + nl.join(add) + nl + s[i:]
with io.open('plan.md', 'w', encoding='utf-8', newline='') as f:
    f.write(s)
