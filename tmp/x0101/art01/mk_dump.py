# 1/1 記事3本の dump.py を写して回す・前に書いた記事に同じ組がないか台帳と下書きで見る
import io, glob, os, re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'; N = R + 'tmp/x0101/art01/'
d = io.open(R + 'tmp/x1231/art31/dump.py', encoding='utf-8').read().replace('x1231/art31', 'x0101/art01').replace('12/31 記事3本', '1/1 記事3本')
a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'sakana': r'サカナクション|SAKANAQUARIUM', 'saruwaka': r'猿若祭|二月大歌舞伎', 'karashima': r'辛島美登里|永井真理子', 'matsui': r'松井秀太郎'}" + d[b:]
assert 'x1231' not in d
io.open(N + 'dump.py', 'w', encoding='utf-8').write(d); exec(compile(d, 'dump', 'exec'))
arts = json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']
F = glob.glob(R + 'pickup/**/*.html', recursive=True) + glob.glob(R + 'tmp/pickup*/draft*.md') + [f for f in glob.glob(R + 'tmp/x[01]*/art*/*.md') if not re.search(r'brief|material|sources|fc', os.path.basename(f))]
T = {f: io.open(f, encoding='utf-8', errors='replace').read() for f in F}
for w in ('サカナクション', '猿若祭', '大歌舞伎', '辛島美登里', '永井真理子', '松井秀太郎'):
    print('■', w, '台帳', [x.get('slug') or x.get('name') for x in arts if w in json.dumps(x, ensure_ascii=False)], '下書き・公開', [os.path.relpath(f, R) for f in F if w in T[f]][:8])
print(io.open(N + 'peek.txt', encoding='utf-8').read()[:12000])
