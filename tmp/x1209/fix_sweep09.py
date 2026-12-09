# -*- coding: utf-8 -*-
# 昼の便のぴあの見直しで止まった2件（鍵の中）→ 番人 → HEAD比べ → commit（鍵の外）
#  55696 栃木SC対FC岐阜：プレミアムビューボックスの枠が「11/21 12:00発売」の古い形に戻された（ぴあの行が［発売前］のまま残っている）＝HEAD の「〜12/10 23:59」に戻す
#  55864 全国大学ラグビー：見直しで 1/10 の決勝の枠が足された＝カードの日付を 2027-01-10・dateLabel の終わりを 2027年1月10日(日) に（QC-EVDATE）
import io, os, sys, time, subprocess, datetime
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
assert datetime.date(2027, 1, 10).weekday() == 6
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1209/fix_sweep09.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_sweep1209'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
ok = False
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    assert text.count('\r\r\n') == 0
    E = C.load(text)
    by = {e['id']: e for e in E}
    a = by[55696]
    hit = [t for t in a['tickets'] if t['type'] == '一般発売【プレミアムビューボックス】（栃木 12/13公演）11/21 12:00発売']
    b = by[55864]
    if len(hit) == 1 and b['date'] == '2027-01-02' and b['dateLabel'].endswith('〜2027年1月2日(土) 大阪・栃木・埼玉・東京'):
        hit[0].clear(); hit[0].update({'type': '一般発売【プレミアムビューボックス】（栃木 12/13公演）〜12/10 23:59', 'date': '2026-12-10'})
        b['date'] = '2027-01-10'
        b['dateLabel'] = b['dateLabel'].replace('〜2027年1月2日(土)', '〜2027年1月10日(日)')
        s, end, _ = C.locate(text)
        text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
        assert text.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
        ok = True
        o.write('直した 55696・55864\n')
    else:
        o.write('⚠️ 形が違う hit=%d date=%s label=%s\n' % (len(hit), b['date'], b['dateLabel']))
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-200:] + '\n')
r3 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r3.stdout[-600:] + '\n')
ok = ok and r.stdout.count('描画失敗0') >= 2 and '枠が消えたエントリ 0件' in r3.stdout
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1209/msg_fix_sweep09.txt', 'w', encoding='utf-8').write(
        '12/9 夜（commit だけ・夜の push に乗る）：昼の便のぴあの見直し（組0）の続き＝止めた2件を直した（55696 栃木SC対FC岐阜 プレミアムビューボックスの枠が「11/21 12:00発売」に戻された→HEAD の〜12/10 23:59 に／55864 全国大学ラグビー 1/10 の決勝の枠が足されたのでカードの日付を 2027-01-10 に）＋見直しの heal・reconcile の結果（noon09）・描画失敗0・HEAD比べ 消えた0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1209/msg_fix_sweep09.txt', 'index.html', 'tmp/x1209/noon09.txt', 'tmp/x1209/fix_sweep09.py', 'tmp/x1209/fix_sweep09.txt', 'tmp/x1209/peek_2.py']).returncode
    io.open('tmp/x1209/fix_sweep09.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
print(io.open('tmp/x1209/fix_sweep09.txt', encoding='utf-8').read())
