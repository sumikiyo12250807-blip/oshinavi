# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
k = '- 🐦 16:0x〜17:1x X 4本'
i = s.index(k)
add = ('- 🔧 17:2x 夜通しの番人の残り7件（12/12 発売の枠に締切なし）を heal --ids で読み直し＝道具が安全のため0件適用（tmp/x1213/fix_nd13.txt）'
       '▶ 手で見る4件＝60366 小菅優・60371 鈴木愛美（神奈川の5/15・7/10 の枠が消える形）・61414 FC東京／長崎 企画チケット・66997 エンジン01 長野の2枠'
       '▶ ぴあの URL が消えた3件＝61324 上原理生・66527 ASIAN KUNG-FU GENERATION・66543 マーチングバンド＝pia_kw_search で後継を探す（ぴあの見直しと重ねない＝鎖のあと）' + nl)
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
