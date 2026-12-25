# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('\n') + 1
t = '- 🌙 21:xx 夜通しの鎖（night_chain25.py）は 0:30 を待っている間にメモリ不足で止められた＝集めはまだ1つも始まっていない・鍵なし ▶ 0:33 の目覚ましで1本だけ起こす（22:07 の夜の便では起こさない）'
s = s[:i] + t + nl + s[i:]
with io.open('plan.md', 'w', encoding='utf-8', newline='') as f:
    f.write(s)
