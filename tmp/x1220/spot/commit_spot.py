# -*- coding: utf-8 -*-
# 12/20 13:07 抜き打ちの直しを commit だけ（push は昼の便）＝tmp/x1112/commit.py（個人情報の番人つき）で
import subprocess, sys, io
R = 'C:/Users/user/oshinavi/'
D = 'tmp/x1220/spot/'
io.open(R + D + 'msg_spot.txt', 'w', encoding='utf-8').write(
    '12/20 13:07 抜き打ち30件（commit だけ）：🔴0 🟠9 🟡5 ✅16 → 直した＝31226 sumika 北海道のセブン-イレブン抽選先行（〜12/22 23:59）が抜けていた→ぴあから取り直し／'
    '出演者を売り場どおりに（係2人が別々に読んで一致した名前だけ）＝55687・54219・62088・64821・52885・59555・5465・21505\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48ZDPwGw9zhhvp2J5q\n')
fs = ['index.html'] + [D + f for f in ('sample.py', 'brief.md', 'ids.txt', 'result_1.md', 'result_2.md', 'peek1.py', 'peek2.py', 'fix_cast.py', 'fix_cast.txt', 'commit_spot.py')]
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', R + D + 'msg_spot.txt'] + fs, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-400:], r.stderr[-300:])
