import sys, os
D = os.path.dirname(os.path.abspath(__file__))
n = int(sys.argv[1])
out = []
for f in sys.argv[2:]:
    p = os.path.join(D, f)
    s = open(p, encoding='utf-8').read() if os.path.exists(p) else 'MISSING'
    out.append('===== ' + f + '\n' + s[:n])
open(os.path.join(D, 'ext_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
