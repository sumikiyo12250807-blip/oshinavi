# -*- coding: utf-8 -*-
# 37693 FEST VAINQUEUR＝3マン（終わった）に、名前の違うワンマンが混ざっていた → 公演名ごとに分ける（同じ名前だけ1枚＝feedback_tour_consolidate）
#   37693＝BEYOND（1月・3公演）／新しい2枚＝暴レンタイン2027（2月・5公演）・暴れ納め（12/26・12/28）。64888 浮寝鳥に発売時刻 10:00
#   引数なし＝e+ の題名を読んで titles.json に／--apply＝当てる
import copy, html, io, json, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1226/'; B = 'https://eplus.jp/sf/detail/0492600001-'
PLAN = [
    ('BEYOND', 'FEST VAINQUEUR 2027 ONEMAN TOUR『BEYOND』', ['P0030522', 'P0030523', 'P0030524'], '全国ツアー（Yogibo HOLY MOUNTAIN／SHIBUYA REX／名古屋 ell.SIZE）', '東京・大阪・愛知', '2027-01-31', '2027年1月9日(土)〜2027年1月31日(日) 全国ツアー'),
    ('暴レンタイン', 'FEST VAINQUEUR ONEMAN LIVE『暴レンタイン2027』', ['P0030525', 'P0030526', 'P0030527'], '全国ツアー（高田馬場CLUB PHASE／Yogibo HOLY MOUNTAIN／HOLIDAY NEXT NAGOYA）', '東京・大阪・愛知', '2027-02-23', '2027年2月7日(日)〜2027年2月23日(火) 全国ツアー'),
    ('暴れ納め', 'FEST VAINQUEUR 2026 LIVE 『暴れ納め』', ['P0030520', 'P0030521'], 'ROCKTOWN／高田馬場CLUB PHASE', '東京・大阪', '2026-12-28', '2026年12月26日(土)・12月28日(月)'),
]
if '--apply' not in sys.argv:
    R = {}
    for _, _, ps, *_ in PLAN:
        for p in ps:
            h = urllib.request.urlopen(urllib.request.Request(B + p + 'P021001', headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read().decode('utf-8', 'replace')
            t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h))))
            m = re.search(r'<title>(.*?)</title>', h, re.S)
            R[p] = dict(title=re.sub(r'\s+', ' ', html.unescape(m.group(1))) if m else '', venue=re.findall(r'会場[:：]? ?.{0,45}', t)[:2])
            print(p, R[p]); time.sleep(4)
    json.dump(R, io.open(D + 'fest_titles.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit()
R = json.load(io.open(D + 'fest_titles.json', encoding='utf-8'))
for k, _, ps, *_ in PLAN:
    for p in ps:
        assert k in R[p]['title'], (p, k, R[p]['title'])
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fest_split'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); n0 = len(E)
    i = next(x for x, e in enumerate(E) if e['id'] == 37693); src = E[i]; nid = max(e['id'] for e in E) + 1
    out, used = [], 0
    for n, (k, name, ps, venue, pref, date, label) in enumerate(PLAN):
        T = [t for t in src['tickets'] if any(p in t['url'] for p in ps) and not (t['date'] < '2026-12-26')]
        assert T, k
        e = copy.deepcopy(src); used += len(T)
        e.update(id=37693 if n == 0 else nid + n - 1, name=name, artist='FEST VAINQUEUR (フェスト ヴァンクール)', venue=venue, prefecture=pref, date=date, dateLabel=label, tickets=T)
        e['links']['eplus'] = T[0]['url']; out.append(e)
    gone = [t for t in src['tickets'] if t['date'] < '2026-12-26']
    assert used + len(gone) == len(src['tickets']), (used, len(gone), len(src['tickets']))
    E[i:i + 1] = out
    u = next(e for e in E if e['id'] == 64888); t = u['tickets'][0]
    assert t['type'].endswith('12/27発売〜'); t['type'] = t['type'].replace('12/27発売〜', '12/27 10:00発売〜')
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>') and len(C.load(x)) == n0 + 2
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    ok = g.returncode == 0 and '描画失敗0' in g.stdout
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
finally:
    os.remove(LK)
print(g.stdout[-200:], '新しいid', nid, nid + 1, '外した過去の枠', len(gone), 'OK' if ok else '戻した')
if ok:
    io.open('logs/removed_2026-12-26.md', 'a', encoding='utf-8').write('\n## 12/26 37693 FEST VAINQUEUR を公演名ごとに分けた（BEYOND 37693・暴レンタイン2027 %d・暴れ納め %d）＝受付の終わった枠 %d を外した\n%s\n' % (nid, nid + 1, len(gone), '\n'.join('- %s %s' % (t['type'], t['url']) for t in gone)))
    io.open(D + 'msg_fest.txt', 'w', encoding='utf-8').write('12/26（commit だけ・昼の push で公開）：FEST VAINQUEUR 37693 を公演名ごとに3枚に（BEYOND・暴レンタイン2027・暴れ納め）・浮寝鳥 64888 の発売時刻 10:00\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
    print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_fest.txt', 'index.html', 'logs/removed_2026-12-26.md', D + 'fest_split.py'], capture_output=True).returncode)
