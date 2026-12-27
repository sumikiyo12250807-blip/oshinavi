# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
p = 'tmp/x1227/vid/sns_1231.txt'
s = io.open(p, encoding='utf-8', newline='').read()
a = '朝10時と、夜8時から10時に始まる発売を字幕で流してるわ。'
b = '朝10時と、夜8時・8時半・10時に始まる発売を字幕で流してるわ。'
assert s.count(a) == 2, s.count(a)
s = s.replace(a, b)
c = 'ゼロカランは、同じライブに出るのよ。'
d = c + 'ザ・プラン9の公演は、回ごとに出る人が違うわ。'
assert s.count(c) == 2, s.count(c)
s = s.replace(c, d)
with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(s)
for t in ('sns_page1231.py', 'pub_sns1231.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1227/vid/' + t], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(t, r.returncode, r.stdout[-600:], r.stderr[-800:])
h = io.open('tmp/x1227/vid/sns1231pub/index.html', encoding='utf-8').read()
print('字数', len(h), '直しの文', h.count(b), h.count('回ごとに出る人が違うわ'), '古い文', h.count(a), '#oshinavi', h.count('#oshinavi'))
