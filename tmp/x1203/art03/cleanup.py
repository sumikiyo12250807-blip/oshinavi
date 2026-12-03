import os, glob
D = os.path.dirname(os.path.abspath(__file__))
n = 0
for p in glob.glob(os.path.join(D, 'raw_*')) + [os.path.join(D, 'ext_out.txt')]:
    if os.path.exists(p):
        os.remove(p); n += 1
print('removed', n, 'left raw:', len(glob.glob(os.path.join(D, 'raw_*'))))
