# 読んだ売り場のページから、文に使う分の中身だけ出す（読むだけ）
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/x0102src/'
for k, a, b in [(x.split(':')[0], int(x.split(':')[1]), int(x.split(':')[2])) for x in sys.argv[1:]]:
    print('\n######', k); print(io.open(D + k + '.txt', encoding='utf-8').read()[a:b].replace('\n', ' / '))
