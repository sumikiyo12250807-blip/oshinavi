# -*- coding: utf-8 -*-
# 今夜（12/13 夜の push 85477c9 のあと〜いま）に増えたカードを売り場ごとに数える＋夜通しの各段の最後の行
import io, os, subprocess, sys, collections, glob, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
o = io.open('tmp/x1213/count_night14.txt', 'w', encoding='utf-8')
o.write(time.strftime('%m/%d %H:%M') + '\n')
def ev(rev):
    t = subprocess.run(['git', 'show', rev + ':index.html'], capture_output=True).stdout.decode('utf-8')
    return {e['id']: e for e in C.load(t)}
A = ev('85477c9')
B = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
new = [B[i] for i in B if i not in A]
gone = [i for i in A if i not in B]
def vend(e):
    u = (' '.join(t.get('url') or '' for t in e.get('tickets') or []) + ' ' + ' '.join(v or '' for k, v in (e.get('links') or {}).items() if k != 'amazon')).lower()
    for k, n in (('fany', 'FANY'), ('tiget', 'TIGET'), ('corich', 'CoRich'), ('ticketpay', 'チケットペイ'), ('tickebo', 'チケボ'), ('ticketdive', 'TicketDive'), ('eplus', 'e+'), ('rakuten', '楽天'), ('kokuchpro', 'こくちーず'), ('pia.jp', 'ぴあ')):
        if k in u:
            return n
    return 'ほか'
c = collections.Counter(vend(e) for e in new)
o.write('カード %d → %d・増えた %d %s・消えた %d\n' % (len(A), len(B), len(new), c.most_common(), len(gone)))
o.write('新着（genre new）%d\n' % sum(1 for e in B.values() if e.get('genre') == 'new'))
fs = sorted(glob.glob('tmp/x1213/**/*.txt', recursive=True), key=os.path.getmtime)[-6:]
for f in fs:
    L = io.open(f, encoding='utf-8', errors='replace').read().splitlines()
    o.write('== %s %s\n%s\n' % (f, time.strftime('%H:%M', time.localtime(os.path.getmtime(f))), '\n'.join(l[:200] for l in L[-3:])))
r = subprocess.run(['wmic', 'process', 'where', "name='python.exe'", 'get', 'CommandLine'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('== 動いている python\n' + '\n'.join(l.strip()[-120:] for l in r.stdout.splitlines() if 'python' in l.lower()) + '\n')
o.close()
print('ok')
