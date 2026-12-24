# -*- coding: utf-8 -*-
# 12/24 id71700 IVE（韓国のグループ）のジャンルを jpop → kpop（memory feedback_kpop_vs_yougaku・ほかに IVE のカードが無くて数えが空だった）→ 画面の番人 → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ive'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(t)
    e = [x for x in E if x['id'] == 71700][0]
    assert e['name'].startswith('IVE') and e['genre'] == 'jpop', (e['name'], e['genre'])
    e['genre'] = 'kpop'
    e['_genreBy'] = 'FC先行＝韓国のグループ（memory feedback_kpop_vs_yougaku）'
    s, end, _ = C.locate(t)
    t = t[:s] + C.dump(E, C.is_compact(t), '\r\n') + t[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r.returncode == 0 and '描画失敗0' in r.stdout and h.count('\r\r\n') == 0
print('番人', r.returncode, r.stdout.strip()[-120:], 'CRCRLF', h.count('\r\r\n'), ok)
if ok:
    io.open('tmp/x1224/fc/msg_ive.txt', 'w', encoding='utf-8').write(
        '12/24 昼（commit だけ）：id71700 IVE単独公演 MUFGスタジアム（ファンクラブ先行で足したカード）のジャンルを J-POP → K-POP（韓国のグループ・ほかに IVE のカードが無く同じ出演者の札を数えられなかった）\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/fc/msg_ive.txt', 'tmp/x1224/fc/fix_ive.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print('commit', c.returncode)
