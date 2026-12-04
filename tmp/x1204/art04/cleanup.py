import os, glob
D = r'C:\Users\user\oshinavi\tmp\x1204\art04'
n = 0
for f in glob.glob(os.path.join(D, 'raw_*')) + [os.path.join(D, x) for x in ('cut_out.txt', 'check_out.txt', 'dow_out.txt')]:
    if os.path.exists(f):
        os.remove(f); n += 1
print(n, 'removed; left raw:', len(glob.glob(os.path.join(D, 'raw_*'))))
