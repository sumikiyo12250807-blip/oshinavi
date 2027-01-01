# 1/2 発売の X 3本：言い回しを2つ直す・点検の道具・確認ページと予約の道具を写して作るだけ（X は開かない）
import glob, io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s): compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8').write(s)
S, X = 'tmp/x1231/x/', 'tmp/x0101/x/'
def rep(f, a, b):
    s = rd(X + 'post/' + f)
    if a in s: io.open(X + 'post/' + f, 'w', encoding='utf-8').write(s.replace(a, b))
rep('mat01.txt', 'モネにも影響を与えた画家、ブーダンの展覧会が京都に来る前に、前売りが明日1/2(土)の朝10時に発売になるの。', 'モネにも影響を与えた画家、ブーダンの展覧会の前売りが、明日1/2(土)の朝10時に発売になるの。')
rep('mat02.txt', '全脳杯は、9人の芸人さんが大喜利で勝負するライブで、MCはしずるの純よ。', '全脳杯は、9人の芸人さんが出る大喜利のライブで、MCはしずるの純よ。')
def mv(s):
    for a, b in (('2027-01-01', '2027-01-02'), ('matome0101x', 'matome0102x'), ('oshinavi_0101_', 'oshinavi_0102_'), ('tmp/x1231/', 'tmp/x0101/'), ('_0101', '_0102'), ('1/1発売', '1/2発売'), ('1/1(金)', '1/2(土)'), ('1月1日', '1月2日'), ('1/1 発売', '1/2 発売')): s = s.replace(a, b)
    return s
for a, b in (('mk_page_0101.py', 'mk_page_0102.py'), ('mk_sched_go.py', 'mk_sched_go.py'), ('mkjs.py', 'mkjs.py'), ('wrap01.py', 'wrap02.py'), ('chk01.py', 'chk02.py')):
    s = mv(rd(S + a)); assert 'x1231' not in s, a
    if b == 'chk02.py': s = s[:s.index("for who, day in")] + s[s.index("A = json.load"):].replace("('東京女子プロレス', '小林旭')", "('サカナクション', '辛島美登里＆永井真理子', '猿若祭二月大歌舞伎')")
    wr(X + b, s)
io.open(X + 'page_notes_0102.txt', 'w', encoding='utf-8').write('''今夜も3本。1本目は 19:31 から、15分おき
1本目は、京都のブーダン展の前売りと、札幌の丸いシールの夜景の展覧会を頭に置いた
お笑いは、見取り図と COWCOW。音楽は、浅草の花やしきも会場になる「浅草 GO NUTS!!」と、きのホ。・sacra
記事の1行は音楽に（サカナクション、辛島美登里＆永井真理子、猿若祭）
お笑いと音楽の2本には、1/2 のまとめ動画をつける
''')
os.makedirs('tmp/video/matome0102x', exist_ok=True)
for x in ('chk02.py', 'mk_page_0102.py', 'mk_sched_go.py'):
    q = subprocess.run([sys.executable, '-X', 'utf8', X + x], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('===', x, q.returncode, q.stdout[-3500:], q.stderr[-900:])
print(rd(X + 'mk_sched.txt')[-900:])
