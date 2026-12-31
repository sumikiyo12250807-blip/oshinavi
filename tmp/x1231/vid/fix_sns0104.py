# 別の係の確かめで出た4か所を直す → 文のページを作り直す
import io, subprocess, sys
N = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
s = io.open(N + 'sns_0104.txt', encoding='utf-8').read()
for a, b, k in (
    ('#春とヒコーキ', '#春とヒコーキ土岡', 2),
    ('夜中0時から夜10時45分にかけて始まる発売を字幕で流してるわ。', '1月4日になってすぐの夜中0時から、夜10時45分にかけて始まる発売を字幕で流してるわ。', 1),
    ('ØMI はファンクラブ会員の抽選先行よ。', 'ØMI は有料のファンクラブ会員（CDL Crew）の抽選先行よ。アイマイ！はトーク番組の公開収録の観覧なの。', 1)):
    assert s.count(a) == k, (a, s.count(a)); s = s.replace(a, b)
io.open(N + 'sns_0104.txt', 'w', encoding='utf-8').write(s)
for x in ('sns_page0104.py', 'pub_sns0104.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout, r.stderr[-500:])
h = io.open(N + 'sns0104pub/index.html', encoding='utf-8').read()
print('インスタの字', h.count('Instagram'), h.count('インスタ'), '#oshinavi', h.count('#oshinavi'), 'なし画像', h.count('<img'))
import re
print(re.findall(r'YouTube タイトル（[^）]*）', h)); print(s)
