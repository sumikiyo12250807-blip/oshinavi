# -*- coding: utf-8 -*-
# 昨夜（12/21 夜の push b171c4ff → 12/22 朝 44a59e34）に増えたカード・消えたカードを売り場ごとに数える
import io, subprocess, sys, os, re, collections
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
def load(h):
    txt = subprocess.run(['git', 'show', h + ':index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    return {x['id']: x for x in C.locate(txt)[2]}
def vendor(x):
    s = str(x.get('links', '')) + str(x.get('tickets', ''))
    for k, w in (('fany', 'FANY'), ('corich', 'CoRich'), ('ticketdive', 'TicketDive'), ('tiget', 'TIGET'), ('t.pia.jp', 'ぴあ'), ('eplus', 'e+'), ('ticketdive', 'TicketDive'), ('fany', 'FANY'), ('tiget', 'TIGET'),
                 ('rakuten', '楽天'), ('livepocket', 'livePocket'), ('kokuchpro', 'こくちーず'), ('corich', 'CoRich'),
                 ('ticketpay', 'チケットペイ'), ('confetti', 'カンフェティ')):
        if k in s:
            return w
    return 'ほか'
A, B = load('b171c4ff'), load('44a59e34')
add = [B[i] for i in B if i not in A]
gone = [A[i] for i in A if i not in B]
out = ['昨夜〜今朝に増えたカード %d 件（どれも新着に入る）' % len(add)]
for k, v in collections.Counter(vendor(x) for x in add).most_common():
    out.append('  %s %d' % (k, v))
out.append('消えたカード %d 件（うち振り分け済み %d・新着 %d）' % (len(gone), sum(1 for x in gone if x.get('genre') != 'new'), sum(1 for x in gone if x.get('genre') == 'new')))
for k, v in collections.Counter(vendor(x) for x in gone).most_common():
    out.append('  %s %d' % (k, v))
io.open('tmp/x1222/night_diff22.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
