# 2回目の確かめを受けて直す → 確認ページ・指紋・予約の材料を作り直す／15時発売の締切を入れる／控えと記録
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
X = 'tmp/x1231/x/'
def go(a, t=600):
    q = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=t); print('==', a[0], q.returncode, q.stdout[-500:], q.stderr[-400:]); return q
R = {'mat01': [('有料会員じゃない人の先行は、', '一般の先行は、'), ('in 大阪／大阪', '／大阪')],
     'mat03': [('the posis／人造ネオン／shoals ほか／東京（予約）\n他にも数件あるわ', 'the posis／人造ネオン／shoals ほか／東京（予約）\n他にも10件以上あるわ'), ('他にも20件以上あるわ', '他にも30件以上あるわ')]}
for k, L in R.items():
    p = X + 'post/%s.txt' % k; s = io.open(p, encoding='utf-8').read()
    for a, b in L: assert s.count(a) == 1, (k, a, s.count(a)); s = s.replace(a, b)
    s = s.replace('」／大阪', '」／大阪'); io.open(p, 'w', encoding='utf-8').write(s)
assert go([X + 'wrap01.py']).returncode == 0
assert go(['tmp/x1231/td_n31.py', '--apply']).returncode == 0
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-200:]); assert r.returncode == 0
r = subprocess.run(['node', 'tools/check_order.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('並び', r.returncode, r.stdout[-200:])
print(io.open(X + 'post/mat01.txt', encoding='utf-8').read()[:420])
