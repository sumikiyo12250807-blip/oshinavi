# 別の係の確かめを受けて3か所直す → 表紙・文のページ・公開用 index.html（1回だけ）
import io, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
N = 'C:/Users/user/oshinavi/tmp/x0102/vid/'
def rep(f, L):
    s = io.open(N + f, encoding='utf-8').read()
    for a, b in L: assert s.count(a) == 1, a; s = s.replace(a, b)
    io.open(N + f, 'w', encoding='utf-8').write(s)
rep('sns_0106.txt', [('朝10時は一般発売、松元ヒロと林家たい平が出る公演は朝11時から始まる先行なの。', '朝10時は一般発売で、モグライダーともしげが出る公演は発売と同じ1月6日よ。松元ヒロと林家たい平が出る公演は、朝11時から始まる先行なの。'),
                     ('花いろはは夜8時から、Blueberry Girls は夜10時からなの。', '花いろはは夜8時から10時まで何回かに分けて、Blueberry Girls は夜10時からなの。')])
rep('thumb0106.py', [("l3='朝11時・昼12時・夜8時'", "l3='朝11時・昼12時・午後3時'")])
for x in ('thumb0106.py', 'sns_page0106.py', 'pub_sns0106.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout, r.stderr[-500:])
h = io.open(N + 'sns0106pub/index.html', encoding='utf-8').read(); print('#oshinavi', h.count('#oshinavi'), '画像', h.count('<img'), '1/5', h.count('1/5'))
