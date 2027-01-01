# 撮る道具の字化けを直す＋携帯でさわれる試し用の1枚をスクラッチパッドに作る
import io, sys, os, shutil
sys.path.insert(0, 'tools'); import build_artist_pages as B
p = 'tmp/x0101/council/test_list.py'; s = io.open(p, encoding='utf-8', newline='').read(); a = '''<body style="margin:0;display:flex'''
if '<meta charset="utf-8">' + a not in s: assert s.count(a) == 1; s = s.replace(a, '<meta charset="utf-8">' + a); io.open(p, 'w', encoding='utf-8', newline='').write(s)
h = io.open('artists.html', encoding='utf-8').read(); assert B.GTAG in h
h = h.replace(B.GTAG, '').replace('href="artist/', 'target="_blank" rel="noopener" href="https://oshinavi.jp/artist/').replace('href="index.html"', 'target="_blank" rel="noopener" href="https://oshinavi.jp/"').replace('<link rel="canonical" href="https://oshinavi.jp/artists.html">', '')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/listtry/'; os.makedirs(D + 'img', exist_ok=True); shutil.copy('img/neon_street2.webp', D + 'img/')
io.open(D + 'index.html', 'w', encoding='utf-8').write(h); print(len(h.encode()) // 1000, 'KB', 'gtag' in h)
