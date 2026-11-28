# -*- coding: utf-8 -*-
# 公開済み（git に入っている）tmp/ のファイルに残るメールアドレスを、commit の決まり文句（noreply）を外して数える（読むだけ）
#  すちこ本人のアドレス（git の設定に入っている名前の前半）があるかも別に数える
import io, re, subprocess, collections, os
os.chdir('C:/Users/user/oshinavi')
EM = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
SKIP = ('noreply@anthropic.com',)
tracked = [f for f in subprocess.run(['git', 'ls-files', 'tmp'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.splitlines()]
by_dom = collections.Counter(); files = collections.defaultdict(set); own = []
for f in tracked:
    try:
        if os.path.getsize(f) > 5_000_000:
            continue
        s = io.open(f, encoding='utf-8', errors='ignore').read()
    except Exception:
        continue
    for e in set(EM.findall(s)):
        if e in SKIP or e.lower().endswith(('.png', '.jpg', '.gif', '.svg', '.webp', '.css', '.js')) or '@2x' in e or '@3x' in e:
            continue
        dom = e.split('@')[1].lower()
        by_dom[dom] += 1
        files[dom].add(f)
        if e.lower().startswith('sumikiyo'):
            own.append(f)
out = io.open('tmp/x1128/art28/email_scan.txt', 'w', encoding='utf-8')
out.write('すちこ本人のアドレスが入った公開ファイル %d\n' % len(set(own)))
for f in sorted(set(own))[:30]:
    out.write('  ' + f + '\n')
out.write('\n宛先の種類（ドメイン）ごと：\n')
for d, n in by_dom.most_common(60):
    out.write('%s %d ｜ %s\n' % (d, n, ', '.join(sorted(files[d])[:3])))
out.close()
print('ok', len(set(own)), len(by_dom))
