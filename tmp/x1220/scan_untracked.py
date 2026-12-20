# -*- coding: utf-8 -*-
# 夜の push の前に、tmp/x1220 の未登録ファイルに写真・メールアドレスが無いかを見る
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
r = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'tmp/x1220'], capture_output=True, text=True, encoding='utf-8', errors='replace')
fs = [l[3:].strip().strip('"') for l in r.stdout.splitlines()]
img = [f for f in fs if re.search(r'\.(png|jpe?g|webp|heic|gif|mp4|mp3|wav|m4a)$', f, re.I)]
big = [f for f in fs if os.path.isfile(f) and os.path.getsize(f) > 2_000_000]
mail = []
for f in fs:
    if os.path.isfile(f) and not f in img:
        try:
            t = io.open(f, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        if re.search(r'[\w.+-]+@[\w-]+\.[\w.]+', t) and re.search(r'gmail|yahoo|icloud|outlook|sumikiyo', t, re.I):
            mail.append(f)
print('件数', len(fs))
print('写真・音・動画', len(img), img[:30])
print('2MB超', big)
print('メールらしき', mail)
