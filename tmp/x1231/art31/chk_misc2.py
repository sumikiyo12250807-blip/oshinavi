# 直しの裏取り2：読み（クランクイン）・新潟のドリンク代（主催 FOB）・東京 4枚まで（ディスクガレージ）
import html, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
MAIL = re.compile(r'[\w.+-]+@[\w.-]+')
for u, w in (('https://www.crank-in.net/stage/2_5d/194003/3', 'ほんだ|しおた|やた|れお|こうへい'), ('https://www.crank-in.net/stage/2_5d/194003/1', 'ほんだ|しおた|やた'), ('http://www.fobkikaku.co.jp/pfm.php?p=8395', 'ドリンク|SHAKALABBITS|DRINK'), ('https://diskgarage.com/ticket/detail/103116', '枚|ドリンク|20:00')):
    try: b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read()
    except Exception as e: print('▶', u, '読めない', e); continue
    m0 = re.search(rb'charset=["\']?([\w-]+)', b[:3000]); h = b.decode((m0[1].decode() if m0 else 'utf-8'), 'replace')
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h)))); print('▶', u, len(t))
    for m in list(re.finditer(w, t))[:8]: print('  ', MAIL.sub('', t[max(0, m.start() - 70):m.end() + 90]))
    time.sleep(4)
