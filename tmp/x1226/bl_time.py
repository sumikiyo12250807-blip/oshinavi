# -*- coding: utf-8 -*-
# 12/26 Bリーグ「時間未定」の試合＝売り場の saleEndAt が 0:00 から数えた仮の値（〜4/2 2:00＝試合の前に締まって見える）
#  → 時刻が決まるまで「〜試合日」（時刻なし）。ビルダー・番人・いまのカードを直す
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
def fix(f, a, b):
    raw = io.open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in raw else '\n'
    s = raw.replace('\r\n', '\n')
    if b in s:
        return
    assert s.count(a) == 1, (f, s.count(a))
    io.open(f, 'w', encoding='utf-8', newline='').write(s.replace(a, b).replace('\n', nl))
fix('tools/build_bleague_entries.py', "    end = BH.utc_to_jst(d.get('saleEndAt'))\n",
    "    end = BH.utc_to_jst(d.get('saleEndAt'))\n    if end is not None and not stime and end.date().isoformat() == date and end.hour < 6:\n        end = None   # 2026-12-26 時間未定＝0:00 から数えた仮の締切（〜4/2 2:00）＝時刻が決まるまで〜試合日\n")
g = io.open('tools/gate_bleague_slots.py', encoding='utf-8').read()
print(g[g.index("    tm = summ.get('eventStartTime')"):][:420])
fix('tools/gate_bleague_slots.py', "    end = jst(summ.get('saleEndAt'))\n",
    "    end = jst(summ.get('saleEndAt'))\n    if end is not None and end.date().isoformat() == day and end.hour < 6 and not re.match(r'\\d{1,2}:\\d\\d', str(tm or '')):\n        end = None   # 2026-12-26 時間未定＝仮の締切は使わない（ビルダーと同じ決まり）\n")
for f in (['tools/build_bleague_entries.py', '--selftest'], ['tools/gate_bleague_slots.py', '--selftest']):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + f, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(f, r.returncode, (r.stdout + r.stderr)[-200:]); assert r.returncode == 0
if '--apply' not in sys.argv:
    sys.exit()
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'bl_time'); os.close(fd); break
    except FileExistsError:
        time.sleep(4)
n = []
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    for e in E:
        for t in e['tickets']:
            m = re.match(r'(一般販売（\S+ (?:R\d+年 )?(\d+/\d+)公演）.*〜(\d+/\d+)) [0-5]:\d\d$', t['type'])
            if m and 'ticket.bleague.jp' in (t.get('url') or '') and m.group(2) == m.group(3) and not t.get('soldout'):
                t['type'] = m.group(1); n.append(e['id'])
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    ok = r.returncode == 0 and '描画失敗0' in r.stdout
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
finally:
    os.remove(LK)
print('直した', len(n), 'OK' if ok else '戻した', r.stdout[-150:])
if ok:
    io.open('tmp/x1226/msg_bltime.txt', 'w', encoding='utf-8').write('12/26（commit だけ・昼の push で公開）：Bリーグ「時間未定」の試合の仮の締切（〜4/2 2:00）を〜試合日に＝%d枠・ビルダーと番人も同じ決まりに\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n' % len(n))
    print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1226/msg_bltime.txt', 'index.html', 'tools/build_bleague_entries.py', 'tools/gate_bleague_slots.py', 'tmp/x1226/bl_time.py'], capture_output=True).returncode)
