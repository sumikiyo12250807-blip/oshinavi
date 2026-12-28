# おっちゃんのお知らせ4件（公式ページで確かめ・別の係の読み直しと一致した分）＝カード3枚を足し、73612 に枠2つ
# python ochan_add.py [--apply]
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1228/'; LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
def tk(name, lab, start, end, url):   # start＝None なら受付中
    f = lambda s: ('R9年 ' if s[:4] == '2027' else '') + '%d/%d %s' % (int(s[5:7]), int(s[8:10]), s[11:])
    t = {'type': '%s（%s）%s〜%s' % (name, lab, (f(start) + '発売 ') if start else '', f(end)), 'date': end[:10], 'url': url}
    if start: t['startDate'] = start[:10]
    return t
def card(artist, name, date, label, venue, pref, genre, url, tickets):
    return {'artist': artist, 'name': name, 'date': date, 'dateLabel': label, 'venue': venue, 'prefecture': pref, 'genre': genre, '_genre': genre, '_extraGenres': [], '_srcgenre': 'fc:', 'price': None,
            'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, 'official': url}, 'tickets': tickets, 'verified': True, 'verifiedAt': '2026-12-28', '_fcSource': url}
CP = 'https://event.1242.com/events/clpc-budokan/'; cl = '東京 R9年 3/6公演'
SA = 'https://atashi-shuka.bitfan.id/contents/486901'; sp = '愛知・静岡・広島・京都・大阪・石川・埼玉・神奈川'; sl = sp + ' R9年 6/26〜8/15公演'
TU = 'https://www.upfc.jp/helloproject/news_detail.php?@uid=G9RKPrUePYjpxGK3'
ST = 'https://www.singliketalking.jp/news/359880'; ol = '大阪 R9年 6/12公演'
NEW = [
    card('カラフルピーチ', 'オールナイトニッポンPODCAST カラフルピーチのぴっちぴち!! たぶん将来伝説になる前代未聞の公開収録 in 日本武道館', '2027-03-06', '2027年3月6日(土) 東京', '日本武道館', '東京', 'jpop', CP, [
        tk('ファンクラブ先行（会員限定・カラフルピーチ オフィシャルファンクラブ）', cl, None, '2027-01-11 23:59', CP),
        tk('オフィシャル先行（抽選）', cl, '2027-01-20 18:00', '2027-01-31 23:59', CP),
        tk('ぴあ先行（抽選）', cl, '2027-02-01 18:00', '2027-02-08 23:59', CP)]),
    card('斉藤朱夏', '斉藤朱夏 SUMMER TOUR 2027 朱演 〜灼夏 (SHAKKA) 〜', '2027-08-15', '2027年6月26日(土)〜2027年8月15日(日) ' + sp,
         "全国ツアー（エレクトリック・レディ・ランド／LiveHouse浜松窓枠／LIVE VANQUISH／KYOTO MUSE／Banana Hall／RED SUN／HEAVEN'S ROCKさいたま新都心VJ-3／CLUB CITTA'）", sp, 'jpop', SA, [
        tk('ファンクラブ先行（会員限定・「en」朱い糸コース 最速先行）', sl, None, '2027-01-11 23:59', SA),
        tk('ファンクラブ先行（会員限定・「en」有料コース）', sl, '2027-01-14 18:00', '2027-01-24 23:59', SA),
        tk('オフィシャル先行', sl, '2027-01-27 18:00', '2027-02-07 23:59', SA)]),
    card('つばきファクトリー', 'つばきファクトリー FCイベント2026「CAMELLyear end Party」～大忘年会スッペシャル～【配信】', '2027-01-21', '2027年1月8日(金) 16:00〜2027年1月21日(木) 23:59 配信', '動画配信（ファンクラブのマイページで視聴）', '全国', 'jpop', TU, [
        tk('配信チケット（会員限定・ハロー！プロジェクト オフィシャルファンクラブ）', '配信 R9年 1/8〜1/21公演', None, '2027-01-21 22:00', TU)])]
ADD = [tk('ファンクラブ先行 2次（会員限定・SING LIKE TALKING ファンクラブ）', ol, None, '2027-01-11 23:59', ST), tk('ファンクラブ先行 3次（会員限定・SING LIKE TALKING ファンクラブ）', ol, '2027-01-14 12:00', '2027-01-31 23:59', ST)]
for n in NEW: print(n['name'], '|', n['dateLabel'], '|', n['venue']); [print('   ', t['type'], t['date'], t.get('startDate')) for t in n['tickets']]
for t in ADD: print('73612 +', t['type'])
if '--apply' not in sys.argv: sys.exit()
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_add'); os.close(fd); break
    except FileExistsError: time.sleep(3)
ids = []
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); nid = max(e['id'] for e in E)
    for n in NEW:
        if any((e.get('links') or {}).get('official') == n['_fcSource'] for e in E): print('もうある', n['name']); continue
        nid += 1; ids.append(nid); E.append({'id': nid, **n})
    e = next(e for e in E if e['id'] == 73612); have = {t['type'] for t in e['tickets']}
    e['tickets'] += [t for t in ADD if t['type'] not in have]; e['links']['official'] = ST
    a, b, _ = C.locate(s); s = s[:a] + C.dump(E, True) + s[b:]; assert '\r\r\n' not in s
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
finally: os.remove(LK)
print('足した id', ids)
io.open('logs/assigned_2026-12-28.md', 'a', encoding='utf-8').write('\n## 12/28 昼すぎ おっちゃんのお知らせ（公式ページ・別の係の読み直しと一致）\n' + ''.join('- id=%d %s → jpop ／ %s\n' % (i, n['name'][:50], n['_fcSource']) for i, n in zip(ids, NEW)) + '- id=73612 佐藤竹善 にファンクラブ先行 2次・3次\n')
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-300:])
g = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('gate_fields', g.returncode, g.stdout[-700:])
if r.returncode == 0 and '描画失敗0' in r.stdout and g.returncode == 0:
    io.open(D + 'msg_ochan.txt', 'w', encoding='utf-8').write('12/28 昼すぎ（commit だけ・夜の push で公開）：おっちゃんのお知らせ4件＝カラフルピーチ 武道館・斉藤朱夏 ツアー・つばきファクトリー配信のカードを足し、佐藤竹善 73612 にファンクラブ先行 2次・3次\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48PYyMDuo3e4L16PmC\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_ochan.txt', 'index.html', 'logs/assigned_2026-12-28.md', D + 'ochan_add.py', D + 'ochan_fc.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('commit', c.returncode, (c.stdout + c.stderr)[-300:])
