# -*- coding: utf-8 -*-
import io, json, os
os.chdir('C:/Users/user/oshinavi')
def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, x): io.open(p, 'w', encoding='utf-8', newline='').write(x)
p = 'tmp/x_media_log.json'; x = rd(p); a = ' ],\r\n "_followers_note"' if '\r\n' in x else ' ],\n "_followers_note"'
nl = '\r\n' if '\r\n' in x else '\n'
assert x.count('  }' + nl + a) == 1
x = x.replace('  }' + nl + a, nl.join(['  },', '  {', '   "date": "2026-12-27",', '   "count": 99,', '   "src": "プロフィール実測 14:4x（12/26 も 99・7日の表示 93.8K・プロフィールを見た 63）"', '  }', '']) + a)
json.loads(x); wr(p, x)
p = 'tmp/tiktok/trials.md'; x = rd(p); nl = '\r\n' if '\r\n' in x else '\n'
x = x.rstrip() + nl + nl.join([
 '- 12/27 X：「主役を最初に」の判定＝&TEAM 839・NMB48 91（主役16本のまん中 344 の上と下）＝最初に出せば伸びるとは言えない（2本だけ）→ 次の案＝主役を単独にせず、まとめ1本のいちばん上に置く（X の文面と一緒にすちこに見せて OK をもらってから）。判定 12/29',
 '- 12/27 サイト：11/24 の横長ボタンの見直し＝affiliate_click 28日ずつ 49 → 90（見た人は 1,656 → 1,837）＝増えている。季節・公演の違いと自分たちの分が混ざるので、ボタンだけのおかげとは言い切れない。報酬は未確認', ''])
wr(p, x)
p = 'plan.md'; x = rd(p); nl = '\r\n' if '\r\n' in x else '\n'
i = x.index('- 📤 ✅ 12/27 13:39 昼の push')
x = x[:i] + '- 📊 ✅ 12/27 14:37 数字の日報 → tmp/x1227/numbers_1227.md ▶ 16:07 の X 準備で「主役を単独にせず、まとめのいちばん上に置く」案を文面と一緒にすちこに見せる' + nl + x[i:]
wr(p, x)
