# 1/3 発売の X 3本：点検・確認ページ・予約の道具を写して作るだけ（X は開かない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
rd = lambda p: io.open(p, encoding='utf-8').read()
S, X = 'tmp/x0101/x/', 'tmp/x0102/x/'
def mv(s):
    for a, b in (('matome0102x', 'matome0103x'), ('oshinavi_0102_', 'oshinavi_0103_'), ('tmp/x0101/', 'tmp/x0102/'), ('_0102', '_0103'), ('1/2発売', '1/3発売'), ('1/2(土)', '1/3(日)'), ('1月2日', '1月3日'), ('1/2 発売', '1/3 発売')): s = s.replace(a, b)
    return s
for a, b in (('mk_page_0102.py', 'mk_page_0103.py'), ('mk_sched_go.py',) * 2, ('mkjs.py',) * 2, ('wrap02.py', 'wrap03.py'), ('chk02.py', 'chk03.py')):
    s = mv(rd(S + a)); assert 'x0101' not in s and '0102_' not in s, a
    if b == 'chk03.py':
        t = s.replace("('サカナクション', '辛島美登里＆永井真理子', '猿若祭二月大歌舞伎')", "('アルルカン LIVE TOUR 2027', '杏子', '三大ピアノ協奏曲の響宴')"); assert t != s; s = t
    compile(s, b, 'exec'); io.open(X + b, 'w', encoding='utf-8').write(s)
io.open(X + 'page_notes_0103.txt', 'w', encoding='utf-8').write('''今夜も3本。1本目は 19:31 から、15分おき
1本目は、花園近鉄ライナーズの試合と若手演出家コンクールを頭に置いた
お笑いは、島田珠代・あぁ～しらき・キンタロー。の3人の公演。音楽は、NMB48 と SUPER☆GiRLS とワタナベフラワー
頭に置いた人のページへのリンクを、各投稿に1本だけ足した
お笑いと音楽の2本には、1/3 のまとめ動画をつける
''')
os.makedirs('tmp/video/matome0103x', exist_ok=True)
for x in (['chk03.py'], ['mk_page_0103.py'], ['mk_sched_go.py']):
    q = subprocess.run([sys.executable, '-X', 'utf8', X + x[0]], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('===', x, q.returncode, q.stdout[-3500:], q.stderr[-900:])
q = subprocess.run([sys.executable, '-X', 'utf8', 'tools/x_artist_link.py', '--check'] + [X + 'post/mat0%d.txt' % i for i in (1, 2, 3)], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(q.returncode, q.stdout, q.stderr[-500:])
print(rd(X + 'mk_sched.txt')[-900:])
