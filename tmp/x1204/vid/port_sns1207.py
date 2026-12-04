# -*- coding: utf-8 -*-
# 12/7・12/8 の TikTok＋YouTube の文のページ＝12/6 の道具（tmp/x1202/vid/mk_sns_page1206.py）を写す
import io, subprocess, sys
p = io.open('C:/Users/user/oshinavi/tmp/x1202/vid/mk_sns_page1206.py', encoding='utf-8').read()
for a, b in (("X = 'C:/Users/user/oshinavi/tmp/x1202/vid/'", "X = 'C:/Users/user/oshinavi/tmp/x1204/vid/'"),
             ("'tiktok_1206.txt'", "'tiktok_1207_1208.txt'"), ("'sns_note1206.txt'", "'sns_note1207.txt'"),
             ("'sns_1206.html'", "'sns_1207_1208.html'"), ('<title>12/6 SNS の文</title>', '<title>12/7・12/8 SNS の文</title>'),
             ('<h1>12/6 発売のまとめ2本', '<h1>12/7・12/8 発売のまとめ4本')):
    assert a in p, a
    p = p.replace(a, b)
io.open('C:/Users/user/oshinavi/tmp/x1204/vid/mk_sns_page1207.py', 'w', encoding='utf-8').write(p)
r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tmp/x1204/vid/mk_sns_page1207.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open('C:/Users/user/oshinavi/tmp/x1204/vid/port_sns1207.txt', 'w', encoding='utf-8').write('%s %s %s' % (r.returncode, r.stdout[-300:], r.stderr[-800:]))
