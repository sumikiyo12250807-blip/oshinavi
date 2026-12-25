# -*- coding: utf-8 -*-
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
for i in range(20):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pickup_list'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    print('かぎが空かない', open(LK).read()); sys.exit(1)
try:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/pickup_list.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.returncode, r.stdout[-700:], r.stderr[-500:])
finally:
    os.remove(LK)
r = subprocess.run(['git', 'diff', '--stat', '--', 'index.html', 'pickup/index.html', 'tools/pickup_articles.json', 'tools/pickup_list.py'], capture_output=True, text=True)
print(r.stdout)
