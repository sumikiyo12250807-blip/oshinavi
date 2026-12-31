# -*- coding: utf-8 -*-
# 12/30 記事3本の dump.py を写して回す・前に書いた記事に同じ組がないか台帳と下書きで見る
import io, glob, os, re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
N = R + 'tmp/x1230/art30/'
d = io.open(R + 'tmp/x1229/art29/dump.py', encoding='utf-8').read().replace('x1229/art29', 'x1230/art30').replace('12/29 記事3本', '12/30 記事3本')
a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'ikizulive': r'イキヅライブ|いきづらい部', 'haruhata': r'春畑道哉', 'bakusho': r'爆生', 'kebabs': r'KEBABS', 'birthday': r'The Birthday(?!.*生誕)', 'matsui': r'松井秀太郎'}" + d[b:]
assert 'x1229' not in d
io.open(N + 'dump.py', 'w', encoding='utf-8').write(d)
exec(compile(d, 'dump', 'exec'))
W = ['イキヅライブ', '春畑', '爆生', 'KEBABS', 'The Birthday', '松井秀太郎']
arts = json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']
for w in W:
    h = [x.get('slug') or x.get('name') for x in arts if w in json.dumps(x, ensure_ascii=False)]
    fs = []
    for f in glob.glob(R + 'pickup/**/*.html', recursive=True) + glob.glob(R + 'tmp/pickup*/draft*.md') + glob.glob(R + 'tmp/x1[12]*/art*/*.md'):
        t = io.open(f, encoding='utf-8', errors='replace').read()
        if w in t:
            fs.append(os.path.relpath(f, R).replace('\\', '/'))
    print('■', w, '台帳', h, '下書き・公開', fs[:12])
print(io.open(N + 'peek.txt', encoding='utf-8').read())
