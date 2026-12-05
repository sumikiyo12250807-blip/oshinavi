# -*- coding: utf-8 -*-
# 12/5 記事3本の登録を dump.txt / peek.txt に（x1204/art04/dump.py の写し）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1204/art04/dump.py', encoding='utf-8').read()
s = s.replace('x1204/art04', 'x1205/art05').replace('# 12/4 記事3本', '# 12/5 記事3本')
s = s.replace("KEYS = {'tmr': r'T\\.M\\.Revolution|西川貴教', 'oginome': r'荻野目洋子', 'siena': r'シエナ・ウインド'}",
              "KEYS = {'shinkigeki': r'新喜劇出前ツアー|アキ＆ケン', 'takagi': r'[髙高]木竜馬', 'sadie': r'^Sadie$|Sadie ', 'baby': r'ベイビーブー', 'fusuya': r'フースーヤ単独'}")
assert 'shinkigeki' in s
io.open('tmp/x1205/art05/dump.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, 'tmp/x1205/art05/dump.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open('tmp/x1205/art05/mkdump.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-2000:]))
