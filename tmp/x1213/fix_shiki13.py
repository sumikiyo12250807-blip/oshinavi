# -*- coding: utf-8 -*-
# 12/13 夜：96 劇団四季の 12月公演の一般発売 2枠＝ぴあ 2541294 の文言が「販売終了」（tmp/pia_statustext.txt・22:1x）
#  DELETE_GATE 1＝販売終了は消さない → soldout＋saleEnded＋saleEndedSince
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-13'
LK = 'tmp/x1112/index.lock'
TYPES = ['一般発売（東京 12/2〜12/31公演）〜12/31 12:45', '12月公演 一般発売']
o = io.open('tmp/x1213/fix_shiki13.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_shiki13'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    e = [x for x in E if x['id'] == 96][0]
    for ty in TYPES:
        r = [t for t in e['tickets'] if t['type'] == ty]
        if len(r) != 1:
            o.write('⚠️ 見つからない %s (%d)\n' % (ty, len(r))); warn += 1; continue
        t = r[0]
        t['soldout'] = True; t['soldoutSince'] = T; t['saleEnded'] = True; t['saleEndedSince'] = T
        o.write('id96 販売終了の印 %s\n' % ty)
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == crlf0 == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
r3 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r3.stdout[-400:] + '\n')
ok = '描画失敗0' in r.stdout and warn == 0 and '枠が消えたエントリ 0件' in r3.stdout
o.write('ok=%s\n' % ok)
o.flush()
if ok:
    io.open('tmp/x1213/msg_fix_shiki13.txt', 'w', encoding='utf-8').write(
        '12/13 夜（commit だけ）：96 劇団四季 12月公演の一般発売 2枠に販売終了の印（ぴあ 2541294 の文言「販売終了」・消さない）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n')
    o.close()
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1213/msg_fix_shiki13.txt', 'index.html', 'tmp/x1213/fix_shiki13.py', 'tmp/x1213/fix_shiki13.txt']).returncode
    io.open('tmp/x1213/fix_shiki13.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
else:
    o.close()
print('ok' if ok else 'stop')
