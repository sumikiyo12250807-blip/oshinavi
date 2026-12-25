# -*- coding: utf-8 -*-
# 12/30(水)発売のまとめの行＝mk_rows1229.py と rows1229.py を日付だけ替えて同じフォルダに作る（🚨朝の振り分けのあとにもう一度回す）
import io
D = 'C:/Users/user/oshinavi/tmp/x1225/vid/'
r = io.open(D + 'rows1229.py', encoding='utf-8').read()
r = r.replace("'2026-12-29'", "'2026-12-30'").replace('rows1229_', 'rows1230_').replace('12/29(火)', '12/30(水)')
io.open(D + 'rows1230.py', 'w', encoding='utf-8').write(r)
s = io.open(D + 'mk_rows1229.py', encoding='utf-8').read()
i = s.index("for g in ('owarai'")
s = "import io, os, subprocess, sys, json, glob\nos.chdir('C:/Users/user/oshinavi')\nD = 'tmp/x1225/vid/'\n" + s[i:]
s = s.replace('1229', '1230').replace('2026-12-29', '2026-12-30').replace('12/29', '12/30')
exec(compile(s, 'rows1230', 'exec'))
