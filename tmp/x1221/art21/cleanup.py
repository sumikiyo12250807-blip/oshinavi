import glob, os, re
D = os.path.dirname(os.path.abspath(__file__))
n = 0
for p in glob.glob(os.path.join(D, 'raw_*')) + [os.path.join(D, 'view.txt')]:
    if os.path.exists(p):
        os.remove(p); n += 1
S = r'C:\Users\user\AppData\Local\Temp\claude\s\357093093519\scratchpad'
for p in glob.glob(os.path.join(S, '*.jpg')):
    os.remove(p); n += 1
print('消した', n)
hit = []
for p in glob.glob(os.path.join(D, '*')):
    if os.path.isfile(p):
        t = open(p, encoding='utf-8', errors='replace').read()
        if re.search(r'[\w.+-]+@[\w-]+\.[a-z]{2,}', t):
            hit.append(os.path.basename(p))
print('メールアドレスらしい文字のあるファイル', hit)
print('残り raw', len(glob.glob(os.path.join(D, 'raw_*'))))
