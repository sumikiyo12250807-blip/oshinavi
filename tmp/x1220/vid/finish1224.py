# -*- coding: utf-8 -*-
# 12/24 の2本の仕上げ（すちこ「動画いいわね」12/20 夕方）：長さを測って SNS の文に入れる → ページを作り直す → インスタ用 29・30 番
import io, re, subprocess, sys, cv2
sys.stdout.reconfigure(encoding='utf-8')
DL = 'C:/Users/user/Downloads/'
X = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
L = {}
for k in ('owarai', 'jpop'):
    c = cv2.VideoCapture(DL + 'oshinavi_1224_%s_matome.mp4' % k)
    sec = c.get(cv2.CAP_PROP_FRAME_COUNT) / c.get(cv2.CAP_PROP_FPS)
    L[k] = '%d分%02d秒' % divmod(round(sec), 60)
    print(k, round(sec, 2), L[k])
t = io.open(X + 'sns_1224.txt', encoding='utf-8').read()
t = re.sub(r'（長さは書き出してから入れる・曲 [^）]*）', '', t)
blk = t.split('===== ')
for i, b in enumerate(blk):
    k = 'owarai' if 'owarai_matome' in b else 'jpop' if 'jpop_matome' in b else None
    if k:
        first = b.split('\n', 1)
        blk[i] = re.sub(r'（\d分\d\d秒）', '', first[0]).rstrip() + '（%s）\n' % L[k] + first[1]
t = '===== '.join(blk)
io.open(X + 'sns_1224.txt', 'w', encoding='utf-8').write(t)
print([l for l in t.split('\n') if l.startswith('=====')])
for f in ('sns_page1224.py', 'pub_sns1224.py'):
    r = subprocess.run([sys.executable, X + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-100:], r.stderr[-400:])
# インスタ用（insta1223.py の形・番号 29・30）
s = io.open('C:/Users/user/oshinavi/tmp/x1219/vid/insta1223.py', encoding='utf-8').read()
s = s.replace('tmp/x1219/vid/sns_1223.txt', 'tmp/x1220/vid/sns_1224.txt').replace("], 27)", "], 29)")
s = s.replace('12月23日', '12月24日').replace('_1223_', '_1224_').replace('1223', '1224')
assert "], 29)" in s and 'x1220/vid/sns_1224' in s
s = s.replace("assert not re.search(r'ぶん|の分", "assert not re.search(r'の分")   # 12/24 はねこのぶんちゃんが文に出る（「ぶん」の禁止は「〜の分」の読み違い用）
io.open(X + 'insta1224.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, X + 'insta1224.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('insta', r.returncode, r.stdout[-300:], r.stderr[-600:])
