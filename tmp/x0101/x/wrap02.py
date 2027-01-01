# 確認ページを置く所を作る・指紋と予約の JS を作り直す（動画はそのまま）
import glob, hashlib, io, os, re, shutil, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
X = 'tmp/x0101/x/'
subprocess.run([sys.executable, '-X', 'utf8', X + 'mk_page_0102.py'], check=True)
o = ''
for f in sorted(glob.glob(X + 'post/*.txt')):
    t = io.open(f, encoding='utf-8').read(); o += '%s %s 字数%d\n' % (os.path.basename(f), hashlib.sha256(re.sub(r'\s', '', t).encode('utf-8')).hexdigest(), len(t))
old = io.open(X + 'mk_sched.txt', encoding='utf-8').read(); i = old.index('動画 owarai')
io.open(X + 'post_hash.txt', 'w', encoding='utf-8').write(o); io.open(X + 'mk_sched.txt', 'w', encoding='utf-8').write(o + old[i:])
for a in (['mat01', '19', '31'], ['mat02', '19', '46', 'v'], ['mat03', '20', '01', 'v']):
    subprocess.run([sys.executable, '-X', 'utf8', X + 'mkjs.py'] + a, check=True)
A = "document.querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
B = "(document.querySelector('[role=\"dialog\"]')||document).querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
for f in glob.glob(X + 'js_*.txt'):
    j = io.open(f, encoding='utf-8').read()
    if A in j and B not in j: j = j.replace(A, B); io.open(f, 'w', encoding='utf-8').write(j)
    print(f[-14:], B in j)
os.makedirs(X + 'pub', exist_ok=True); shutil.copy(X + 'xcheck_0102.html', X + 'pub/index.html')
h = io.open(X + 'pub/index.html', encoding='utf-8').read(); print(o, h.count('<article'), h[:400])
