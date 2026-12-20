# -*- coding: utf-8 -*-
# 12/24 SNS の文のページ：sns_page1224 → pub_sns1224（独立FC 🔴0・🟠1🟡1 を直したあと）
import subprocess, sys
X = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
for f in ('sns_page1224.py', 'pub_sns1224.py'):
    r = subprocess.run([sys.executable, X + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, r.stdout[-200:], r.stderr[-600:])
