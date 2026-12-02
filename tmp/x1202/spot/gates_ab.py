# -*- coding: utf-8 -*-
# 12/2 gate_fields A・B の直し（53694 出演者の欄の注意書き・57773 県「全国」）のあと：画面の番人・HEAD比べ・CRCRLF → commit
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/spot/'
log = io.open(D + 'gates_ab.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-1500:], r.stderr.strip()[-600:])); log.flush()
    return r
r = run(['node', 'tools/gate_badge_render.js'])
g = run([sys.executable, 'tools/gate_fields.py'])
hc = run([sys.executable, 'tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
m = re.search(r'集計: A (\d+) / B (\d+)', g.stdout)
log.write('CRCRLF %d ／ A・B %s\n' % (h.count('\r\r\n'), m.groups() if m else '?'))
ok = '描画失敗0' in r.stdout and h.count('\r\r\n') == 0 and '枠が消えたエントリ 0件' in hc.stdout and m and m.groups() == ('0', '0')
if ok:
    io.open(D + 'msg_ab.txt', 'w', encoding='utf-8').write(
        '12/2 昼（commit だけ・夜の push）：gate_fields A・B の残り2件＝53694 我ら演歌第7世代（出演者の欄に e+ の「本公演はスタンプ&ギフト対象…」が続いていた→外した）／'
        '57773 ニッポン クラフト ビア フェスティバル in いたばし（会場1つで県「全国」→東京）＋plan.md に抜き打ちの結果\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_ab.txt', 'index.html', 'plan.md', D + 'fix_ab.py', D + 'fix_ab2.py', D + 'gates_ab.py', D + 'plan_add.py'])
else:
    log.write('🚨 止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
