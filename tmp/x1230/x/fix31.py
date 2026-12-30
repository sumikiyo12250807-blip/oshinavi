# ファクトチェックの直し：3本の文＋index.html の 70249 当日券 10:30→10:45（TIGET の公式ページどおり）
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
P = 'tmp/x1230/x/post/'
R = {'mat01': [('鼻や前脚でかるたを取るの。\n', '鼻や前脚でかるたを取る催しは、1/7(木)までよ。\n'),
               ('元日から1/7(木)までは毎日14:45から', '元日からは、毎日14:45にはじまるカピバラのごはんの時間もあるの。\n@@'),
               ('紅白のアマクサクラゲも、1/7(木)まで見られるわよ。', 'カピバラも、紅白のアマクサクラゲの展示も、同じ1/7(木)までだわ。'),
               ('大阪キャンピングカーショー2027／大阪\n', '大阪キャンピングカーショー2027／大阪（前売り）\n'),
               ('ウジェーヌ・ブーダン展／京都\n', 'ウジェーヌ・ブーダン展／京都（前売り）\n'),
               ('新春もちつき体験／東京\n', '新春もちつき体験／東京（当日の予約）\n')],
     'mat02': [('お～い！久馬、浅越ゴエ、ヤナギブソン、きょうくん、爆ノ介と、出る人は公演によって変わるの。', 'お～い！久馬と爆ノ介は全部の公演に出て、浅越ゴエ、ヤナギブソン、きょうくんは出る公演が決まっているの。')],
     'mat03': [('10:30 WaChaフェス', '10:45 WaChaフェス'), ('推し活のうちわを作るページもあるの。', '推し活のうちわを手作りするセットも、ボタンから探せるの。'),
               ('21:00 Kitty_z 定期公演／東京\n', '21:00 Kitty_z 定期公演／東京（Sチケット）\n'), ('P1QUE 定期公演／東京\n', 'P1QUE 定期公演／東京（前売り）\n')]}
for k, L in R.items():
    t = io.open(P + k + '.txt', encoding='utf-8').read()
    for a, b in L:
        assert t.count(a) == 1, (k, a, t.count(a)); t = t.replace(a, b)
    t = re.sub(r'@@[^\n]*\n', '', t)
    io.open(P + k + '.txt', 'w', encoding='utf-8').write(t)
print(io.open(P + 'mat01.txt', encoding='utf-8').read()[:420])
LK = 'tmp/x1112/index.lock'; t0 = time.time()
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix31'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 90: print('鍵が空かない＝index はあとで', io.open(LK, encoding='utf-8').read()); sys.exit(3)
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s); n = 0
    for e in E:
        if 68066 <= e['id'] <= 68076: print(e['id'], [x for x in ('久馬', '爆ノ介', '浅越ゴエ', 'ヤナギブソン', 'きょうくん') if x in e['artist']])
        if e['id'] == 70249:
            for x in e['tickets']:
                if '当日券' in x['type'] and '12/31 10:30発売' in x['type']: x['type'] = x['type'].replace('12/31 10:30発売', '12/31 10:45発売'); n += 1; print(x['type'])
    assert n == 2
    o = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(o) == E and abs(len(o) - len(s)) < 50
    io.open('index.html', 'w', encoding='utf-8', newline='').write(o); print('index 直した', n)
finally: os.remove(LK)
