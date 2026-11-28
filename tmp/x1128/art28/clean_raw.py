# -*- coding: utf-8 -*-
# 記事の材料で取ってきたページの写し（raw_*・fc_*）にメールアドレスが残る＝tmp/ は公開されるので消す
#  art28（今日）は全部消す／art2x の過去分は「git に入っているか」と「メールアドレスがあるか」を数えて報告（消すかは下で決める）
import io, os, re, glob, subprocess
os.chdir('C:/Users/user/oshinavi')
EM = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
out = io.open('tmp/x1128/art28/clean_raw.txt', 'w', encoding='utf-8')
n = 0
for f in glob.glob('tmp/x1128/art28/raw_*') + glob.glob('tmp/x1128/art28/fc_*.txt*'):
    os.remove(f); n += 1
out.write('art28 の写しを消した %d\n' % n)
tracked = set(subprocess.run(['git', 'ls-files', 'tmp'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.splitlines())
hits = []
for f in glob.glob('tmp/x11*/art*/*') + glob.glob('tmp/pickup*/*'):
    if os.path.isdir(f):
        continue
    try:
        s = io.open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    em = set(EM.findall(s)) - {e for e in EM.findall(s) if e.endswith(('.png', '.jpg', '.gif', '.svg', '.webp', '.css', '.js'))}
    if em:
        hits.append((f.replace('\\', '/'), len(em), f.replace('\\', '/') in tracked))
out.write('メールアドレスの残るファイル %d（git に入っている %d）\n' % (len(hits), sum(1 for h in hits if h[2])))
for h in hits:
    out.write('%s %d %s\n' % (h[0], h[1], 'git' if h[2] else '-'))
out.close()
print('ok', n, len(hits), sum(1 for h in hits if h[2]))
