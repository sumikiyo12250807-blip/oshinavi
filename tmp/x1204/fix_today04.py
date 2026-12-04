# -*- coding: utf-8 -*-
# 12/4 夜：今日発売で締切の無い5枚を、ぴあの今のページどおりに（tmp/x1204/peek_today.txt・19:33 に読んだ）
#  5400 ロックンロール＝キャンセル待ち 12/5公演は「～12/5 15:00」受付中 → 締切を入れる／当日引換券 12/5公演は「予定枚数終了」→ 売り切れの印
#        12/6公演の発売前2枠（当日引換券 12/5 12:00発売・キャンセル待ち 12/5 15:00発売）が無ければ足す（締切は公演日 12/6 で締める）
#  50369・59138・61423＝ぴあの一般発売は1行だけ。名前の変わる前の古い枠（12/4 10:00発売）が新しい枠と並んで残った → 古い枠を外す
#  57516 ベイマス＝一般発売がぴあで「予定枚数終了」→ 売り切れの印
#  ヒールのあとで中身が変わっていたら、その枠は触らずに書き出す
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-04'
LK = 'tmp/x1112/index.lock'
U5400 = 'https://t.pia.jp/pia/event/event.do?eventCd=2631836'
o = io.open('tmp/x1204/fix_today04.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1204'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    by = {e['id']: e for e in E}
    def find(i, s):
        r = [t for t in by[i]['tickets'] if t['type'] == s]
        if len(r) != 1:
            o.write('⚠️ id%d 見つからない（ヒールで変わった？）%s\n' % (i, s))
            return None
        return r[0]
    # 5400
    t = find(5400, 'キャンセル待ち受付（東京 12/5公演）12/4 15:00発売')
    if t:
        t['type'] = 'キャンセル待ち受付（東京 12/5公演）〜12/5 15:00'; t['date'] = '2026-12-05'
        o.write('id5400 締切を入れた → %s\n' % t['type'])
    t = find(5400, '当日引換券（東京 12/5公演）12/4 12:00発売')
    if t and not t.get('soldout'):
        t['soldout'] = True; t['soldoutSince'] = T
        o.write('id5400 売り切れの印 %s\n' % t['type'])
    have = [x['type'] for x in by[5400]['tickets'] if '12/6公演' in x['type']]
    if have:
        o.write('id5400 12/6公演の枠はもうある（足さない）%s\n' % have)
    else:
        by[5400]['tickets'][0:0] = [
            {'type': '当日引換券（東京 12/6公演）12/5 12:00発売', 'date': '2026-12-06', 'startDate': '2026-12-05', 'url': U5400},
            {'type': 'キャンセル待ち受付（東京 12/6公演）12/5 15:00発売', 'date': '2026-12-06', 'startDate': '2026-12-05', 'url': U5400},
        ]
        o.write('id5400 12/6公演の発売前2枠を足した（締切は公演日 12/6）\n')
    # 古い名前の枠を外す
    for i, old, new in ((50369, '一般発売（宮城 R9年 3/20公演）12/4 10:00発売', '一般発売【仙台公演】（宮城 R9年 3/20公演）〜3/19 23:59'),
                        (59138, '一般発売（東京 R9年 4/10〜R10年 3/25公演）12/4 10:00発売', '一般発売【連続券】【トリフォニーホール・シリーズ】（東京 R9年 4/10〜R10年 3/25公演）〜4/7 23:59'),
                        (61423, '一般発売（東京 R9年 1/30公演）12/4 10:00発売', '一般発売【八王子大会】（東京 R9年 1/30公演）〜1/29 23:59')):
        if find(i, old) and find(i, new):
            by[i]['tickets'] = [x for x in by[i]['tickets'] if x['type'] != old]
            o.write('id%d 外した（同じぴあの行の古い名前の枠）%s\n' % (i, old))
    # 57516
    t = find(57516, '一般発売（神奈川 12/10〜12/12公演）12/4 12:00発売')
    if t and not t.get('soldout'):
        t['soldout'] = True; t['soldoutSince'] = T
        o.write('id57516 売り切れの印 %s\n' % t['type'])
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == crlf0 == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
r2 = subprocess.run(['node', 'tools/check_order.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r2.stdout[-300:] + '\n')
o.flush()
ok = '描画失敗0' in r.stdout and '⚠️' not in io.open('tmp/x1204/fix_today04.txt', encoding='utf-8').read()
o.write('ok=%s\n' % ok)
o.flush()
if ok:
    io.open('tmp/x1204/msg_fix_today04.txt', 'w', encoding='utf-8').write(
        '12/4 夜（commit だけ）：今日発売で締切の無い5枚をぴあのページどおりに（5400 ロックンロール 締切・売り切れの印・12/6公演の発売前2枠／50369・59138・61423 古い名前の枠を外した／57516 売り切れの印）・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    o.close()
    subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1204/msg_fix_today04.txt', 'index.html', 'tmp/x1204/fix_today04.py', 'tmp/x1204/fix_today04.txt', 'tmp/x1204/peek5.py'])
else:
    o.close()
print('ok' if ok else 'stop')
