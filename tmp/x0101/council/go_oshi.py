# マイ推しと友だちに送るを本物へ：my.html・名前のページ（道具）・トップの入口（1回だけ回す・鍵の中で index.html を書く）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B
m = io.open('tmp/x0101/council/my_page.html', encoding='utf-8').read(); assert m.count('__GTAG__') == 1
# 戻すリンクの番号は、アナリティクスより先に URL から外す（名前は携帯の中だけ、の約束）
PRE = '<script>window.__my=(new URLSearchParams(location.search)).get("my")||"";if(location.search)history.replaceState(null,"",location.pathname)</script>'
io.open('my.html', 'w', encoding='utf-8', newline='\n').write(m.replace('__GTAG__', PRE + B.GTAG))
p = 'js/oshi.js'; s = io.open(p, encoding='utf-8').read(); a = '(new URLSearchParams(location.search).get("my") || "")'; assert s.count(a) == 1
s = s.replace(a, '(window.__my || "")'); a = 'save(cur); history.replaceState(null, "", location.pathname); ga('; assert s.count(a) == 1
io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, 'save(cur); ga('))
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); a = '    o.append("</body></html>")'; L = s.split(a); assert len(L) == 4 and 'oshi.js' not in s
b = '    o.append(\'<script src="../js/oshi.js" defer></script></body></html>\')   # 🆕2027-01-01 マイ推し・友だちに送る'
s = L[0] + b + L[1] + b + L[2] + a + L[3]; io.open(p, 'w', encoding='utf-8', newline='').write(s)
LK = 'tmp/x1112/index.lock'; fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'oshi'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a = '  <a class="artists-link" href="artists.html">'; assert s.count(a) == 1 and 'href="my.html"' not in s; n = len(s)
    s = s.replace(a, '  <a class="artists-link" href="my.html">♥ マイ推しを見る →</a>' + ('\r\n' if '\r\n' in s[:5000] else '\n') + a)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s); print('index', n, '→', len(s))
finally: os.remove(LK)
t = 'tmp/x0101/council/test_oshi.py'; s = io.open(t, encoding='utf-8').read(); s = s.replace("MY.replace('__GTAG__', '')", "io.open('my.html', encoding='utf-8').read().replace(B.GTAG, '')").replace("'''<pre id=\"o\">", "'''<meta charset=\"utf-8\"><pre id=\"o\">")
io.open(t, 'w', encoding='utf-8').write(s)
