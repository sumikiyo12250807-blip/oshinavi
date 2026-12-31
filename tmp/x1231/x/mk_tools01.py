# 1/1 発売の X 3本：確認ページと予約の道具を写して作るだけ（X は開かない）
import glob, io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s): compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8').write(s)
S, X = 'tmp/x1230/x/', 'tmp/x1231/x/'
def mv(s):
    for a, b in (('x1230', 'x1231'), ('matome1231x', 'matome0101x'), ('oshinavi_1231_', 'oshinavi_0101_'), ('_1231', '_0101'), ('12/31発売', '1/1発売'), ('12/31(木)', '1/1(金)'), ('12月31日', '1月1日'), ('12/31 発売', '1/1 発売')): s = s.replace(a, b)
    return s
s = mv(rd(S + 'mk_page_1231.py')); assert 'x1230' not in s; wr(X + 'mk_page_0101.py', s)
s = mv(rd(S + 'mk_sched_go.py')); assert 'matome0101x' in s and 'x1230' not in s; wr(X + 'mk_sched_go.py', s)
wr(X + 'mkjs.py', mv(rd(S + 'mkjs.py')))
io.open(X + 'page_notes_0101.txt', 'w', encoding='utf-8').write('''今夜も3本。1本目は 19:31 から、15分おき
1本目は、元日の朝10時に先行が始まる日本陸上競技選手権大会を頭に置いた
お笑いは、なんばグランド花月の3月の本公演。音楽は「結いのおと 2027」と @onefive のフェス
記事は、1本目に東京女子プロレス、音楽に小林旭を1行ずつ（どちらも、もう載せてある記事）
お笑いと音楽の2本には、1/1 のまとめ動画をつける
''')
for x in ('mk_page_0101.py', 'mk_sched_go.py'):
    q = subprocess.run([sys.executable, '-X', 'utf8', X + x], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(x, q.returncode, q.stdout[-600:], q.stderr[-900:])
print(rd(X + 'mk_sched.txt')[-1200:])
for f in glob.glob('C:/Users/user/Downloads/oshinavi_0101_*'): print(os.path.basename(f), os.path.getsize(f) // 1000, 'KB')
