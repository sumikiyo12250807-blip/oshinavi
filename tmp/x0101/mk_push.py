# 夜の push の道具を 12/31 の写しから作る
import io, re
s = io.open('tmp/x1231/push_n31.py', encoding='utf-8').read()
def r(a, b, n=1):
    global s
    assert s.count(a) >= 1, a; s = s.replace(a, b)
r("D = 'tmp/x1231/'", "D = 'tmp/x0101/'"); r('push_n31', 'push_n01'); r('# 12/31 19:45', '# 1/1 19:45')
r('12/31 夜の push（今日2回目）＝夕方の TicketDive の締切・売り切れの直し：prepush', '1/1 夜の push（今日2回目）＝名前のページに先の締切・マイ推し・友だちに送る・新しいボタン／ファンクラブ先行7件／ぴあの取り直し・県の穴うめ：prepush')
s = re.sub(r'session_01\w+', 'session_01FQDm4BSEHtavx8tWrGUMtw', s)
r("'plan.md'], capture", "'plan.md', 'tools/artist_official_x.json'], capture")
r("w('止める行: %r' % bad)", """_h = io.open('artist/36386.html', encoding='utf-8').read()
for _k in ('js/oshi.js', 'btn_oshinavi_see.png', 'いま受付中'):
    if _k not in _h: bad.append('名前のページに %s がない' % _k)
g = subprocess.run([sys.executable, 'tools/gate_artist_pages.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); w(g.stdout[-200:])
if g.returncode: bad.append('gate_artist_pages')
w('止める行: %r' % bad)""")
s = re.sub(r"for f in \('css/neon.css'.*?\):", "for f in ('my.html', 'js/oshi.js', 'artist/36386.html', 'artist/50.html', 'img/btn_oshinavi_see.png', 'privacy.html', 'css/neon.css', 'pickup/index.html'):", s)
io.open('tmp/x0101/push_n01.py', 'w', encoding='utf-8').write(s); compile(s, 'x', 'exec'); print('ok')
