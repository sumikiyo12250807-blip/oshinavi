# -*- coding: utf-8 -*-
# 1/3 の2本を Downloads/インスタ用/ に 49・50 番で置く（X 用の小さい版の写し・Instagram の文・表紙）＝insta1229.py の形
import io, re, shutil, subprocess, sys
DL = 'C:/Users/user/Downloads/'
OUT = DL + 'インスタ用/'
src = io.open('C:/Users/user/oshinavi/tmp/x1230/vid/sns_0103.txt', encoding='utf-8').read()
assert not re.search(r'未就学|手数料|身分証|本人確認|電子チケット', src)
TX = {}
for blk in src.split('===== ')[1:]:
    fn = re.search(r'(oshinavi_\d+_\w+_matome)\.mp4', blk).group(1)
    TX[fn] = blk.split('Instagram：\n', 1)[1].strip()
    TX[fn] = re.sub(r'(?m)^#(?!oshinavi)', '#oshinavi #', TX[fn])
for i, (k, jp) in enumerate([('jpop', 'J-POP'), ('owarai', 'お笑い')], 49):
    name = '%d_1月3日_%s' % (i, jp)
    shutil.copyfile(DL + 'oshinavi_0103_%s_matome_x.mp4' % k, OUT + name + '.mp4')
    shutil.copyfile(DL + 'oshinavi_0103_%s_thumb.jpg' % k, OUT + name + '_表紙.jpg')
    io.open(OUT + name + '.txt', 'w', encoding='utf-8-sig').write(TX['oshinavi_0103_%s_matome' % k] + '\n')
    print(name)
subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/x1210/vid/insta_cover_fit.py'])
