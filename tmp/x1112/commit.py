# -*- coding: utf-8 -*-
# 使い方: python tmp/x1112/commit.py <メッセージのファイル（Co-Authored-By 込み）> [追加ファイル...]
#   index.html・artists.html・sitemap.xml・artist/・ai_*.html・ai.html・logs/・plan.md・tools/artist_*.json と指定ファイルを add して commit（鍵を持つ）
import subprocess, os, sys, io, glob, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:   # 🆕11/23 鍵は O_CREAT|O_EXCL で取る（exists を見てから書くと、間に別の道具が入れる）
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'commit'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    # 🆕11/30 鍵の中で EVENTS を1件1行に詰めてから add（ヒール・fix_eplus_fails・inject_built・eplus_genre が広げて書く＝11/29 の commit 4本が 73万行の差分だった）
    sys.path.insert(0, 'tools')
    import compact_events as _C
    _h = io.open('index.html', encoding='utf-8', newline='').read()
    _n = _C.compact_text(_h)
    if _n != _h:
        assert len(_C.load(_n)) == len(_C.load(_h)), '詰めたら件数が変わった＝書かない'
        io.open('index.html', 'w', encoding='utf-8', newline='').write(_n)
    files = ['index.html', 'artists.html', 'sitemap.xml', 'artist', 'js', 'ai.html', 'logs', 'plan.md',
             'tools/artist_pages.json', 'tools/artist_rest.json'] + glob.glob('ai_*.html') + sys.argv[2:]
    a = subprocess.run(['git', 'add', '--'] + [f for f in files if os.path.exists(f)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    c = subprocess.run(['git', 'commit', '-F', sys.argv[1]], capture_output=True, text=True, encoding='utf-8', errors='replace')
    io.open('tmp/x1112/commit.txt', 'w', encoding='utf-8').write(f'add {a.returncode} {a.stderr[-300:]}\ncommit {c.returncode}\n{c.stdout[-500:]}\n{c.stderr[-300:]}')
finally:
    os.remove(LK)
