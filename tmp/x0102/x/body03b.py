# ぴあのページの中身（読むだけ）
import io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/325036376371/scratchpad/x0103src/'
for k, w in (('68193', '試合'), ('71424', 'バッハ'), ('71898', 'プリセール'), ('66442', '繁昌亭'), ('51842', 'ジブリ'), ('71767', 'エビカレンダー'), ('71769', 'ミライビト'), ('71544', '天使'), ('67013', '春')):
    try: t = io.open(D + k + '.txt', encoding='utf-8').read()
    except Exception as x: print('\n##', k, x); continue
    i = max(0, t.find(w) - 100); print('\n##', k, len(t), t[i:i + 1100].replace('\n', ' / '))
