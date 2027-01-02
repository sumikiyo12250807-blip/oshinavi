# 材料の行を短くして出す（読むだけ）。1/3 は全部・1/4 1/5 は大きい所だけ見られるよう会場つき
import io, re, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/tmp/x0102/x/material_0103.md', encoding='utf-8').read()
sec = ''; n = 0
for l in s.split('\n'):
    if l.startswith('#'): sec = l; n = 0; print('\n' + l[:90]); continue
    m = re.match(r'- (\d\d:\d\d|\S+) (.*?)\s*｜id(\d+)｜([^｜]*)｜(.*)', l)
    if not m: continue
    n += 1
    if sys.argv[1] == 'a' or n <= 70: print(m[1], m[2][:70], '｜' + m[3], m[4][:20], '｜', re.sub(r'R9年 ', '', m[5])[:60])
