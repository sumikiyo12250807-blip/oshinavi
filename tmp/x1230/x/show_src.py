# 集めた材料の本文を短く並べる（読むだけ）
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
n = int(sys.argv[1])
for k in sys.argv[2:]:
    t = io.open('tmp/x1230/x/src/%s.txt' % k, encoding='utf-8').read().replace('\n', ' ⏎ ')
    print('=== %s\n%s\n' % (k, t[:n]))
