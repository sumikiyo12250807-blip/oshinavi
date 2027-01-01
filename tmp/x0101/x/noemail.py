# 今夜の材料からメールアドレスを消し、売り場の文の控え（src・src31b.txt）を記録待ちから外す
import glob, io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
M = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')
print(subprocess.run(['git', 'reset', '-q', '--', 'tmp/x0101/x/src', 'tmp/x0101/x/src31b.txt'], capture_output=True, text=True).returncode)
n = 0
for f in glob.glob('tmp/x0101/x/**/*', recursive=True):
    if not os.path.isfile(f) or not f.endswith(('.txt', '.md', '.json', '.html', '.py')): continue
    t = io.open(f, encoding='utf-8', newline='').read(); u, k = M.subn('（メールは消した）', t)
    if k: io.open(f, 'w', encoding='utf-8', newline='').write(u); n += k; print(f, k)
print('消した', n)
d = subprocess.run(['git', 'diff', '--cached', '-U0', '--', 'tmp/x1230', 'plan.md', 'tools/amazon_audit.py'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
print('記録待ちに残るアドレス', len([l for l in d.split('\n') if l.startswith('+') and M.search(l)]))
