# -*- coding: utf-8 -*-
# 🆕12/27：買える枠0のカードを売り場で取り直す段（tools/zero_refill.py --third＝3日で一周）→ 点検 → 通った時だけ commit（push しない）
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1226/'
L = io.open(D + 'zero_night26.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    L.write('### %s rc %d\n%s\n%s\n' % (' '.join(a)[:120], r.returncode, r.stdout[-6000:], r.stderr[-800:])); L.flush()
    return r
r = run(['tools/zero_refill.py', '--third'])
m = re.search(r'=== おわり \S+ 直した番号 ([\d,]+)', r.stdout)
if r.returncode or '=== おわり' not in r.stdout:
    L.write('🚨 途中で止まった＝commit しない（tmp/zero_refill.txt を見る）\n'); sys.exit(1)
if not m:
    L.write('直した番号なし\nおわり\n'); sys.exit(0)
g = run(['tools/gate_fields.py', '--ids', m.group(1)]); b = run(['tools/check_badges.py']); s = run(['tools/gate_badge_render.py']); h = run(['tmp/heal_head_compare_1805.py'])
if g.returncode or b.returncode or s.returncode or '枠が消えたエントリ 0件' not in h.stdout:
    L.write('🚨 点検で鳴った＝commit しない（あたしが見て直す）\n'); sys.exit(1)
io.open(D + 'msg_zero_night.txt', 'w', encoding='utf-8').write('12/26 夜通し（commit だけ）：買える枠0のカードを売り場で取り直した（tools/zero_refill.py --third）＝%d枚\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n' % len(m.group(1).split(',')))
run(['tmp/x1112/commit.py', D + 'msg_zero_night.txt', 'index.html'])
L.write('おわり\n')
