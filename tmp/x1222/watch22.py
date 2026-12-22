import io, os, time
for p in ('tmp/x1221/night_chain21.txt', 'tmp/x1222/morning_chain.txt', 'tmp/x1222/am_seq22.txt', 'tmp/x1222/day/day_chain22.txt'):
    f = 'C:/Users/user/oshinavi/' + p
    if not os.path.exists(f):
        print(p, 'まだ無い'); continue
    L = io.open(f, encoding='utf-8', errors='replace').read().strip().splitlines()
    print(p, time.strftime('%H:%M', time.localtime(os.path.getmtime(f))), '｜', L[-1] if L else '')
print('lock', os.path.exists('C:/Users/user/oshinavi/tmp/x1112/index.lock'))
