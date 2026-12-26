# -*- coding: utf-8 -*-
# 12/26 昼：今日発売で売り切れた枠の印・受付が終わった／替わった古い枠を外す・抜き打ちのぴあの出演者 → 番人 → commit → fixes26.done
import copy, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
SO = '42574,49224,53746,62104,66550,69724,70408,70938,71872,72912'
def run(a):
    r = subprocess.run((['node'] if a[0].endswith('.js') else [sys.executable, '-X', 'utf8']) + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('==', ' '.join(a)[:90], r.returncode, r.stdout[-900:], r.stderr[-300:]); return r
def gone(e, t, why):
    e['tickets'].remove(t); print('外した', e['id'], t['type'], '…', why)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fin'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
ok = False
try:
    h0 = io.open('index.html', encoding='utf-8', newline='').read()
    run(['tools/mark_soldout.py', '--ids', SO, '--apply'])
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    for i in map(int, SO.split(',')):
        print(i, [(t['type'], bool(t.get('soldout'))) for t in by[i]['tickets'] if t['date'] >= '2026-12-26'])
    one = lambda i, s: [t for t in by[i]['tickets'] if s in t['type'] and t['type'].endswith('発売') and t['date'] == '2026-12-26'][0]
    for i in (69756, 69757, 69758):
        gone(by[i], one(i, 'セブンイレブン'), 'ぴあ「販売終了」')
    gone(by[64165], one(64165, '群馬・埼玉・長野・静岡'), '県ごとの4枠に替わった')
    gone(by[68185], one(68185, '（チケットぴあ）（福島'), '指定席・自由席の2枠に替わった')
    gone(by[72926], one(72926, '一般発売（東京'), '同じ受付の新しい枠がある')
    for i, s in ((72584, 'プリセール（福岡'), (72875, '【車椅子席】（愛知 R9年 2/27')):
        t = one(i, s); t['soldout'] = True; t['soldoutSince'] = '2026-12-26'; print('売り切れ', i, t['type'])
    k = by[68505]['tickets']; assert len(k) == 8
    k.append({'type': '一般発売（あおむしグリーティングセットチケット）（大阪 R9年 3/20〜5/9公演）〜3/19 23:59', 'date': '2027-03-19', 'soldout': True, 'soldoutSince': '2026-12-26'})
    # 売り切れの枠の締切は売り場に出ていない＝締切を作らない（発売日だけの形にする）
    k[-1].update(type='一般発売（あおむしグリーティングセットチケット）（大阪 R9年 3/20〜5/9公演）12/26 10:00発売', date='2026-12-26', startDate='2026-12-26')
    A = {38740: '尾上松也／城田優／小南満佑子／高野菜々／山崎玲奈／和田琢磨／ジュリアン／松崎悠希／高岡早紀／トラウデン直美',
         5193: '劇団☆新感線／早乙女太一／塩野瑛久／早乙女友貴／柚香光／片岡千之助／桜井日奈子／近藤頌利／河野まさと／木村了／浜中文一／粟根まこと／山口馬木也／藤岡真威人',
         68489: '菊池悠斗／スペル・デルフィン／HUB／木下亨平／三原一晃／石川将也／谷口弘晃／マグニチュード岸和田'}
    for i, a in A.items():
        assert by[i]['artist'] == by[i]['name']; by[i]['artist'] = a
    for i in (53517, 54078):
        by[i]['artist'] = A[38740]
    s, end, _ = C.locate(h)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:])
    run(['tools/compact_events.py', '--apply'])
    x = io.open('index.html', encoding='utf-8', newline='').read()
    g = run(['tools/gate_badge_render.js']); run(['tools/gate_today_started.py'])
    ok = g.returncode == 0 and '描画失敗0' in g.stdout and '\r\r\n' not in x and x.rstrip().endswith('</html>') and len(C.load(x)) == len(E)
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h0)
finally:
    os.remove(LK)
print('OK' if ok else '🚨 戻した')
