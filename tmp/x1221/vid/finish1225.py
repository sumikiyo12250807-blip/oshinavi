# -*- coding: utf-8 -*-
# 12/25 の2本の仕上げ（すちこ「おｋだよ」12/21 夜）＝finish1224.py の形
#   長さを測って SNS の文に入れる・# の行に #oshinavi（毎回）・メモを今の状態に → ページを作り直す → インスタ用 31・32 番
import io, re, subprocess, sys, cv2, os
sys.stdout.reconfigure(encoding='utf-8')
DL = 'C:/Users/user/Downloads/'
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
L = {}
for k in ('owarai', 'jpop'):
    c = cv2.VideoCapture(DL + 'oshinavi_1225_%s_matome.mp4' % k)
    sec = c.get(cv2.CAP_PROP_FRAME_COUNT) / c.get(cv2.CAP_PROP_FPS)
    L[k] = '%d分%02d秒' % divmod(round(sec), 60)
    print(k, round(sec, 2), L[k])
t = io.open(X + 'sns_1225.txt', encoding='utf-8').read()
blk = t.split('===== ')
for i, b in enumerate(blk):
    k = 'owarai' if 'owarai_matome' in b else 'jpop' if 'jpop_matome' in b else None
    if k:
        first = b.split('\n', 1)
        head = re.sub(r'（曲 \d分\d\d秒）|（\d分\d\d秒）', '', first[0]).rstrip()
        blk[i] = head + '（%s）\n' % L[k] + first[1]
t = '===== '.join(blk)
lines = t.split('\n')
for i, l in enumerate(lines):
    if l.startswith('#') and '#oshinavi' not in l:
        lines[i] = l + ' #oshinavi'
t = '\n'.join(lines)
assert t.count('#oshinavi') >= 6, t.count('#oshinavi')
io.open(X + 'sns_1225.txt', 'w', encoding='utf-8').write(t)
print([l for l in t.split('\n') if l.startswith('=====')])
io.open(X + 'sns_note1225.txt', 'w', encoding='utf-8').write(
    '動画はできあがり（すちこ OK 12/21 夜）。名前・時刻は発売の一覧（rows1225）と歌詞の行だけ。'
    '曲：お笑い＝クリスマスのロカビリー・J-POP＝60年代ふうのクリスマスポップ（2曲目に差し替え）。'
    'ねこはすちこの家のぶんちゃん（キジ白）とララちゃん（三毛）。動画と表紙は Downloads の oshinavi_1225_…。\n')
for f in ('sns_page1225.py', 'pub_sns1225.py'):
    r = subprocess.run([sys.executable, X + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-100:], r.stderr[-400:])
# インスタ用（insta1224.py の形・番号 31・32）
s = io.open('C:/Users/user/oshinavi/tmp/x1220/vid/insta1224.py', encoding='utf-8').read()
s = s.replace('tmp/x1220/vid/sns_1224.txt', 'tmp/x1221/vid/sns_1225.txt').replace("], 29)", "], 31)")
s = s.replace('12月24日', '12月25日').replace('_1224_', '_1225_').replace('1224', '1225')
assert "], 31)" in s and 'x1221/vid/sns_1225' in s
s = s.replace("assert not re.search(r'の分|", "assert not re.search(r'")  # ぶんちゃんの「ぶん」とは別。「の分」の禁止はそのまま下で見る
io.open(X + 'insta1225.py', 'w', encoding='utf-8').write(s)
assert not re.search(r'の分|未就学|手数料|身分証|本人確認|電子チケット', t), '禁止の言葉'
r = subprocess.run([sys.executable, X + 'insta1225.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('insta', r.returncode, r.stdout[-300:], r.stderr[-600:])
