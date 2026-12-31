# 12/31 記事3本の dump.py を写して回す・前に書いた記事に同じ組がないか台帳と下書きで見る
import io, glob, os, re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'; N = R + 'tmp/x1231/art31/'
d = io.open(R + 'tmp/x1230/art30/dump.py', encoding='utf-8').read().replace('x1230/art30', 'x1231/art31').replace('12/30 記事3本', '12/31 記事3本')
a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'jokergame': r'ジョーカー・?ゲーム|JOKER GAME', 'kebabs': r'KEBABS', 'shaka': r'SHAKALABBITS|シャカラビッツ', 'arlequin': r'アルルカン(?!・)'}" + d[b:]
assert 'x1230' not in d
io.open(N + 'dump.py', 'w', encoding='utf-8').write(d); exec(compile(d, 'dump', 'exec'))
arts = json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']
F = glob.glob(R + 'pickup/**/*.html', recursive=True) + glob.glob(R + 'tmp/pickup*/draft*.md') + [f for f in glob.glob(R + 'tmp/x1[12]*/art*/*.md') if not re.search(r'brief|material|sources|fc', os.path.basename(f))]
T = {f: io.open(f, encoding='utf-8', errors='replace').read() for f in F}
for w in ('ジョーカー・ゲーム', 'JOKER GAME', 'KEBABS', 'SHAKALABBITS', 'アルルカン'):
    print('■', w, '台帳', [x.get('slug') or x.get('name') for x in arts if w in json.dumps(x, ensure_ascii=False)], '下書き・公開', [os.path.relpath(f, R) for f in F if w in T[f]][:8])
print(io.open(N + 'peek.txt', encoding='utf-8').read()[:9000])
