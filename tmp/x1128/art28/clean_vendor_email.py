# -*- coding: utf-8 -*-
# 公開中の tmp/ で、売り場・主催の問い合わせ先アドレスが入った「ページの写し」（.html .txt .json）を消す
#  画像（.png .jpg）は文字の並びがたまたまアドレスの形に見えるだけ＝触らない
#  道具（.py .md）は消さずに、アドレスの部分だけ *** に置き換える
#  --apply が無ければ一覧だけ
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
APPLY = '--apply' in sys.argv
EM = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.(?:com|jp|net|org|co\.jp|ne\.jp|or\.jp|ac\.jp|gr\.jp|co\.kr|lol|io|info|biz)\b')
SKIP = ('noreply@anthropic.com', 'noreply@github.com')
IMG = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.mp4', '.mp3', '.wav', '.ico', '.pdf')
tracked = subprocess.run(['git', 'ls-files', 'tmp'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.splitlines()
dele, edit = [], []
for f in tracked:
    if f.lower().endswith(IMG) or not os.path.exists(f):
        continue
    try:
        if os.path.getsize(f) > 5_000_000:
            continue
        s = io.open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    em = [e for e in set(EM.findall(s)) if e not in SKIP and 'users.noreply' not in e]
    if not em:
        continue
    if f.lower().endswith(('.py', '.md', '.ps1', '.js')):
        edit.append((f, em))
    else:
        dele.append(f)
out = io.open('tmp/x1128/art28/clean_vendor_email.txt', 'w', encoding='utf-8')
out.write('消す写し %d／アドレスだけ伏せる道具 %d\n' % (len(dele), len(edit)))
for f in dele:
    out.write('消す ' + f + '\n')
for f, em in edit:
    out.write('伏せる %s（%d）\n' % (f, len(em)))
if APPLY:
    for f in dele:
        os.remove(f)
    for f, em in edit:
        b = io.open(f, 'rb').read()
        for e in em:
            b = b.replace(e.encode('utf-8'), b'***')
        io.open(f, 'wb').write(b)
    io.open('tmp/x1128/art28/clean_vendor_email.files', 'w', encoding='utf-8').write('\n'.join(dele + [f for f, _ in edit]))
out.close()
print('ok', len(dele), len(edit), APPLY)
