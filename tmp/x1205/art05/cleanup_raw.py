import glob, os
D = r'C:\Users\user\oshinavi\tmp\x1205\art05'
n = 0
for p in glob.glob(os.path.join(D, 'raw_*')):
    os.remove(p); n += 1
open(os.path.join(D, 'cleanup_raw.txt'), 'w', encoding='utf-8').write('removed %d, left %d\n' % (n, len(glob.glob(os.path.join(D, 'raw_*')))))
