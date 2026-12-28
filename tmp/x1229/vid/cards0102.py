# -*- coding: utf-8 -*-
# 候補のカードの中身を全部出す（読むだけ）＋道具を 1/2 用に写す
import json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
s = open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
by = {e['id']: e for e in E}
for i in (70068, 73074, 71574, 72717, 72718, 73086, 71386, 68297, 73186, 73233, 71326, 73432, 73456, 73542):
    e = by[i]
    print('##', i, e['name'], '|', e.get('artist', '')[:80], '|', e['dateLabel'], '|', {k: v for k, v in e['links'].items() if v})
    for t in e['tickets']: print('    ', t['type'], '|', t.get('startDate'), '|', t.get('url', ''), '| 売切' if t.get('soldout') else '')
r = open('tmp/x1228/vid/rows0101.py', encoding='utf-8').read()
n = r.replace('2027-01-01', '2027-01-02').replace('1/1(金)', '1/2(土)').replace('rows0101', 'rows0102').replace('tmp/x1228/vid/', 'tmp/x1229/vid/')
open('tmp/x1229/vid/rows0102_g.py', 'w', encoding='utf-8').write(n)
for g in ('owarai', 'jpop,rock,utaite', 'idol'):
    p = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1229/vid/rows0102_g.py', g], capture_output=True, text=True, encoding='utf-8')
    print('#####', g, p.returncode, p.stderr[-300:])
    print(open('tmp/x1229/vid/rows0102_%s.txt' % g.replace(',', '_'), encoding='utf-8').read())
