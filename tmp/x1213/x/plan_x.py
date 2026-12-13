# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
k = '- 🎬'
i = s.index(k)
add = ('- 🐦 16:0x〜17:1x X 4本（12/14 発売 105件・tmp/x1213/x）主役＝仙台89ERS のホーム4試合（ゼビオアリーナ仙台・2/3 千葉ジェッツ ほか・明日 19:00 一般販売）・独立FC ❌1 直した（スポーツの「ほかにも数件」）・スターダムは撮影会なので外した '
       '確認ページ https://claude.ai/artifact/HvwqvjWe6GR3FDjZ3yt7hC ▶ すちこの「予約して」待ち → python tmp/x1213/x/mk_sched_go.py 19 31 → python tmp/x1213/x/fix_js_dialog.py（動画は Downloads の oshinavi_1214_*_x）' + nl)
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
