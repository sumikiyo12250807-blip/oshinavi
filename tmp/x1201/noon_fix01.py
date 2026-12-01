# -*- coding: utf-8 -*-
# 12/1 昼の番人 gate_today_started で鳴った8枠（ぴあの実ページを gate_today_peek.py で見た）
#  ① 発売日のうちに「予定枚数終了」＝売り切れの印（消さない）：28452 めざましクラシックス 清水／55841 “わ”で奏でる 東京／55874 ラーメン赤猫 先行上映会／58973 扇辰・白酒ふたり会／58976 銀座の貞鏡II（ぴあの枠）
#  ② 締切の入った同じ受付の枠がもう別にある＝古い「12/1 発売」の枠が残っただけ＝その1枠だけ外す（カードは消さない）：
#     36199 坊ん倶樂 1/19（【1/19（火）18:30公演】〜1/18 23:59 がある・ぴあ rlsCd=001）／53857 早稲田大阪ウィンドバンド 配信（〜2/20 19:00 がある）／60578 杉山清貴 配信（〜1/6 21:00 がある）
import io, os, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
SOLD = {28452: '一般発売（静岡 R9年 2/7公演）12/1 10:00発売', 55841: '一般発売（東京 R9年 3/7公演）12/1 10:00発売',
        55874: '一般発売（東京 12/13公演）12/1 10:00発売', 58973: '一般発売（東京 R9年 2/6公演）12/1 10:00発売',
        58976: '一般発売（東京 R9年 4/9公演）12/1 10:00発売'}
DROP = {36199: ('一般発売（大阪 R9年 1/19公演）12/1 10:00発売', '一般発売【1/19（火）18:30公演】（大阪 R9年 1/19公演）〜1/18 23:59'),
        53857: ('一般発売（全国 R9年 2/20公演）12/1 10:00発売', '一般発売【動画配信】（全国 R9年 2/20公演）〜2/20 19:00'),
        60578: ('配信チケット受付（全国 12/29〜R9年 1/6公演）12/1 12:00発売', '配信チケット受付【動画配信】（全国 12/29〜R9年 1/6公演）〜1/6 21:00')}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'noon_fix01'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = io.open('tmp/x1201/noon_fix01.txt', 'w', encoding='utf-8')
try:
    lines = io.open('index.html', encoding='utf-8', newline='').read().split('\n')
    n_s = n_d = 0
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        i = e.get('id')
        if i not in SOLD and i not in DROP:
            continue
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, i
        if i in SOLD:
            ts = [t for t in e['tickets'] if t.get('type') == SOLD[i]]
            assert len(ts) == 1, (i, SOLD[i])
            ts[0]['soldout'] = True
            ts[0]['soldoutSince'] = '2026-12-01'
            n_s += 1
            log.write('印 id%d %s\n' % (i, SOLD[i]))
        if i in DROP:
            old, keep = DROP[i]
            assert sum(1 for t in e['tickets'] if t.get('type') == keep) == 1, (i, keep)
            before = len(e['tickets'])
            e['tickets'] = [t for t in e['tickets'] if t.get('type') != old]
            assert len(e['tickets']) == before - 1, (i, old)
            n_d += 1
            log.write('外した id%d %s（残す %s）\n' % (i, old, keep))
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
    assert n_s == 5 and n_d == 3, (n_s, n_d)
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
finally:
    os.remove(LK)
import subprocess, sys
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for a in (['tools/gate_today_started.py'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(([sys.executable] + a) if a[0].endswith('.py') else a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n' % (' '.join(a), r.returncode, r.stdout[-1500:]))
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
log.close()
print('ok')
