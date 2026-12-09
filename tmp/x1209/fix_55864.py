# -*- coding: utf-8 -*-
# 55864 全国大学ラグビー：同じぴあの一般発売が「発売の時刻の枠」と「締切の枠」の2つに分かれ、画面に「12/11 23:59」と出る（番人 A）
#  → 1/2：「12/11 18:00発売〜1/1 23:59」の1枠に／1/10：「12/18 18:00発売〜1/9 23:59」の1枠に（鍵の中）→ 番人 → HEAD比べ → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
P = [('一般発売（チケットぴあ）（東京 R9年 1/2公演）12/11 18:00発売', '一般発売（チケットぴあ）（東京 R9年 1/2公演）〜1/1 23:59',
      '一般発売（チケットぴあ）（東京 R9年 1/2公演）12/11 18:00発売〜1/1 23:59', '2027-01-01', '2026-12-11'),
     ('一般発売（チケットぴあ）（東京 R9年 1/10公演）12/18 18:00発売', '一般発売（チケットぴあ）（東京 R9年 1/10公演）〜1/9 23:59',
      '一般発売（チケットぴあ）（東京 R9年 1/10公演）12/18 18:00発売〜1/9 23:59', '2027-01-09', '2026-12-18')]
o = io.open('tmp/x1209/fix_55864.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_55864'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
n = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 55864][0]
    T = e['tickets']
    for a, b, new, d, sd in P:
        ta = [t for t in T if t['type'] == a]; tb = [t for t in T if t['type'] == b]
        if len(ta) == 1 and len(tb) == 1:
            T.remove(ta[0])
            tb[0].clear(); tb[0].update({'type': new, 'date': d, 'startDate': sd})
            n += 1
            o.write('1枠に：%s\n' % new)
    if n == 2:
        s, end, _ = C.locate(text)
        text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
        assert text.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
r3 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r3.stdout[-600:] + '\n')
ok = n == 2 and r.returncode == 0 and r.stdout.count('A違反0') >= 2 and r.stdout.count('描画失敗0') >= 2
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1209/msg_fix_55864.txt', 'w', encoding='utf-8').write(
        '12/9 夜（commit だけ・夜の push に乗る）：55864 全国大学ラグビー＝同じぴあの一般発売が「発売の時刻の枠」と「締切の枠」に分かれ画面に「12/11 23:59」と出ていた（番人 A）→ 1/2 は 12/11 18:00発売〜1/1 23:59・1/10 は 12/18 18:00発売〜1/9 23:59 の1枠ずつに・A違反0・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1209/msg_fix_55864.txt', 'index.html', 'tmp/x1209/fix_55864.py', 'tmp/x1209/fix_55864.txt']).returncode
    io.open('tmp/x1209/fix_55864.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
print(io.open('tmp/x1209/fix_55864.txt', encoding='utf-8').read())
