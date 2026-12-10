# -*- coding: utf-8 -*-
# 12/10 夜：夜の push を止めた画面の番人 A違反2 = 55864 全国大学ラグビー選手権
#  「〜1/1 23:59」「〜1/9 23:59」の枠に startDate（12/11・12/18）が付いたまま＝同じ売り出しの「12/11 18:00発売」「12/18 18:00発売」の枠と二重
#  → 時刻の分かる「〜発売」の枠を残し、時刻のない二重の2枠を外す（発売後は朝の heal が締切の形に直す）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1210/fix_55864.txt', 'w', encoding='utf-8')
DROP = {
    ('一般発売（チケットぴあ）（東京 R9年 1/2公演）〜1/1 23:59', '2026-12-11'): '一般発売（チケットぴあ）（東京 R9年 1/2公演）12/11 18:00発売',
    ('一般発売（チケットぴあ）（東京 R9年 1/10公演）〜1/9 23:59', '2026-12-18'): '一般発売（チケットぴあ）（東京 R9年 1/10公演）12/18 18:00発売',
}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_55864'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 55864][0]
    types = {t['type'] for t in e['tickets']}
    keep = []
    for t in e['tickets']:
        k = (t['type'], t.get('startDate'))
        if k in DROP and DROP[k] in types:
            o.write('外す %s\n' % t)
            continue
        keep.append(t)
    if len(e['tickets']) - len(keep) != 2:
        o.write('⚠️ 外す数が %d\n' % (len(e['tickets']) - len(keep))); warn += 1
    else:
        e['tickets'] = keep
        s, end, _ = C.locate(text)
        text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
        assert text.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run([sys.executable, 'tools/gate_badge_render.py', '--today', '2026-12-10,2026-12-11'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-600:] + '\nrc=%d\n' % r.returncode)
ok = r.returncode == 0 and warn == 0
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1210/msg_fix_55864.txt', 'w', encoding='utf-8').write(
        '12/10 夜（commit だけ）：夜の push を止めた画面の番人 A違反2 を直した＝55864 全国大学ラグビー選手権の「〜1/1 23:59」「〜1/9 23:59」の枠が発売日（12/11・12/18）を持ったまま「12/11 18:00発売」「12/18 18:00発売」の枠と二重になっていた→時刻のない二重の2枠を外した・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1210/msg_fix_55864.txt', 'index.html', 'tmp/x1210/fix_55864.py', 'tmp/x1210/fix_55864.txt', 'tmp/x1210/guard_selftest2.py']).returncode
    io.open('tmp/x1210/fix_55864.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
print('ok' if ok else 'stop')
