# -*- coding: utf-8 -*-
# 今夜の鎖（night_chain13）の見張り＝変わった時だけ終わる（あたしを起こす）
#  終わる時：①「おわり」 ②鎖の python が消えた ③どこかの段が rc≠0
import io, os, re, subprocess, sys, time
LOG = 'C:/Users/user/oshinavi/tmp/x1213/night_chain13.txt'
time.sleep(30)
while True:
    s = io.open(LOG, encoding='utf-8').read() if os.path.exists(LOG) else ''
    if s.rstrip().endswith('おわり'):
        print('おわり'); sys.exit(0)
    bad = re.findall(r'^.* rc=(?!0\b)\d+$', s, re.M)
    if bad:
        print('止まった段: ' + bad[-1]); sys.exit(0)
    r = subprocess.run(['wmic', 'process', 'where', "name='python.exe'", 'get', 'CommandLine'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if 'night_chain13' not in r.stdout:
        print('鎖の python が消えた（止められた）'); sys.exit(0)
    time.sleep(60)
