# -*- coding: utf-8 -*-
# artist/259.html の過去の版で、Achaco!! の先行2枠がどう出ていたか（読むだけ）
import subprocess, io, re
R = 'C:/Users/user/oshinavi/'
o = io.open(R + 'tmp/x1209/look_259_hist.txt', 'w', encoding='utf-8')
r = subprocess.run(['git', 'log', '--format=%h %ad %s', '--date=format:%m/%d %H:%M', '-8', '--', 'artist/259.html'], cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
for line in r.stdout.splitlines():
    h = line.split()[0]
    o.write('== %s\n' % line[:90])
    s = subprocess.run(['git', 'show', h + ':artist/259.html'], cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    m = re.search(r'最終更新：[^／<]*', s)
    o.write('  %s\n' % (m.group(0) if m else '最終更新 なし'))
    i = s.find('Achaco')
    if i < 0:
        o.write('  Achaco なし\n'); continue
    j = s.find('</ul>', i)
    for li in re.findall(r'<li>(.*?)</li>', s[i:j]):
        o.write('  ' + re.sub(r'<[^>]+>', '', li)[:120] + '\n')
o.close()
