# 公開のページが push した物と同じか（読むだけ）：index.html の件数と直した分・記事3本・記事の一覧
import json, subprocess, sys, time, urllib.request
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
g = lambda p: urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/%s?n=%d' % (p, time.time()), headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read().decode('utf-8', 'replace').replace('\r\n', '\n')
h = lambda p: subprocess.run(['git', 'show', '571662547597:' + p], capture_output=True).stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
import re; a = g(''); fs = list(dict.fromkeys(re.findall(r'ev/events-[\w-]+\.js', a))); T = [g(f) for f in fs]; print(fs, [t[:160] for t in T]); E = []; D = json.JSONDecoder()
for t in T: E += [x for x in D.raw_decode(t, t.index('||[],[') + 5)[0]]
H = C.load(h('index.html')); print('公開のカード', len(E), '／push した物', len(H))
B = {e['id']: e for e in E}
for i in (72724, 72725, 65984, 71937, 45984, 62275, 74576):
    e = B[i]; print(i, e['name'][:30], e['prefecture'], e.get('extraGenres'), [t['type'][:50] + ('売切' if t.get('soldout') else '') for t in e['tickets']][-2:])
for p in ('pickup/a/arlequin2703.html', 'pickup/a/kyoko2702.html', 'pickup/a/sandaipiano2702.html'):
    print(p, '開く', len(g(p)), '手元と同じ', g(p) == h(p))
x = g('pickup/'); print('一覧に', [s in x for s in ('arlequin2703', 'kyoko2702', 'sandaipiano2702')])
