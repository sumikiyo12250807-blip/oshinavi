# -*- coding: utf-8 -*-
# おっちゃんが締切を確かめきれなかった13件を、売り場の生のページで読み直す（読むだけ・書かない）
#   ぴあ 9枚＝reconcile_pia --ids（締切まで枠ごとに照合）／B.LEAGUE 6枚＝gate_bleague_slots --ids（試合ページの HTML から締切を作り直して照合）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1215/ochan/'
for a, out in ((['tools/gate_bleague_slots.py', '--ids', '56479,56491,56516,56522,59870,59873'], 'check13_bleague.txt'),
               (['tools/reconcile_pia.py', '--ids', '10479,45465,59113,59114,59116,60997,66552,66977,67727'], 'check13_pia.txt')):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr))
print('ok')
