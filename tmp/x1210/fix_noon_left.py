# -*- coding: utf-8 -*-
# 12/10 夜：昼の便の照合で残った2件をぴあのとおりに
#  4634 リトルマーメイド シェフ・ミッキー セット＝2/4〜2/14 の回の発売が足されたのに ev.date が 1/31 のまま（QC-EVDATE）→ 2027-02-14
#  66412 Hammer Head Shark＝ぴあは一般発売「販売期間中 〜2026/12/12(土) 23:59」（12/10 夜にぴあのページで確かめた）なのに「12/11 10:00発売」のまま → 〜12/12 23:59
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1210/fix_noon_left.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_noon_left'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    e = by[4634]
    if e['date'] == '2027-01-31':
        e['date'] = '2027-02-14'; o.write('4634 date 2027-01-31 → 2027-02-14\n')
    else:
        o.write('⚠️ 4634 date が %s\n' % e['date']); warn += 1
    r = [t for t in by[66412]['tickets'] if t['type'] == '一般発売（北海道 12/13公演）12/11 10:00発売']
    if len(r) == 1:
        t = r[0]
        t['type'] = '一般発売（北海道 12/13公演）〜12/12 23:59'
        t['date'] = '2026-12-12'
        t.pop('startDate', None)
        o.write('66412 → %s\n' % t)
    else:
        o.write('⚠️ 66412 枠が見つからない\n'); warn += 1
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
ok = '描画失敗0' in r.stdout and warn == 0
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1210/msg_fix_noon_left.txt', 'w', encoding='utf-8').write(
        '12/10 夜（commit だけ・夜の push の後なら朝の push に乗る）：昼の便の照合で残った2件をぴあのとおりに＝4634 リトルマーメイド シェフ・ミッキー セットの公演の終わりを 2/14 に（2/4〜2/14 の回が足されていた）・66412 Hammer Head Shark 一般発売はもう販売期間中 〜12/12 23:59（「12/11 10:00発売」のままだった）・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1210/msg_fix_noon_left.txt', 'index.html', 'tmp/x1210/fix_noon_left.py', 'tmp/x1210/fix_noon_left.txt']).returncode
    io.open('tmp/x1210/fix_noon_left.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
print('ok' if ok else 'stop')
