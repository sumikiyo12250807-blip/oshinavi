# -*- coding: utf-8 -*-
# 電源が切れたあとの確かめ：時刻・鍵・index.html が HEAD と違うか・EVENTS が読めるか・おっちゃんの裏取りの出力・python の数
import io, os, json, subprocess, time, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
print('now', time.strftime('%Y-%m-%d %H:%M:%S'))
LK = 'tmp/x1112/index.lock'
print('lock', os.path.exists(LK), io.open(LK, encoding='utf-8').read() if os.path.exists(LK) else '')
d = subprocess.run(['git', 'diff', '--stat', 'HEAD', '--', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
print('index.html と HEAD の差:', d.strip() or 'なし')
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
print('EVENTS 読めた', len(E), '件・</html> あり' if '</html>' in s[-200:] else '🚨 </html> が無い')
print('未 push', len(subprocess.run(['git', 'log', '--oneline', 'origin/main..HEAD'], capture_output=True, text=True, encoding='utf-8').stdout.splitlines()))
print('git index.lock', os.path.exists('.git/index.lock'))
for f in sorted(glob.glob('tmp/x1215/ochan/*')):
    print('  ', f, os.path.getsize(f), time.strftime('%H:%M', time.localtime(os.path.getmtime(f))))
r = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], capture_output=True, text=True, errors='replace').stdout
print('python', r.count('python.exe'))
