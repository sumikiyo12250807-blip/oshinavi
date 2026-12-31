# ≒JOY・≠ME の2枚（74516・74517）を、同じ組のほかのカード（74312〜74314）と同じアイドルの札に（道具は出演者の名前が完全に同じ時だけ数えるので J-POP になっていた）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, E = C.locate(s); E = C.load(s); M = {e['id']: e for e in E}
    for i in (74516, 74517):
        assert M[i]['genre'] == 'jpop' and M[i]['artist'] in ('≒JOY', '≠ME'); M[i]['genre'] = 'idol'; M[i]['_genreBy'] = '同じ組のほかのカード（74312〜74314）と同じアイドル'
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E; C.check(s, n, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally: os.remove(LK)
p = 'logs/assigned_2026-12-31.md'; t = io.open(p, encoding='utf-8').read()
io.open(p, 'w', encoding='utf-8').write(t.replace('コンサート「≒JOY 5th ANNIVERSARY PREMIUM CONCERT → jpop', 'コンサート「≒JOY 5th ANNIVERSARY PREMIUM CONCERT → idol').replace('振替公演 → jpop', '振替公演 → idol')); print('ok')
