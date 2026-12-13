# -*- coding: utf-8 -*-
# 12/13 夜：昼の reconcile_pia の 🚨MISSING 2件をぴあのページどおりに（20:2x に web で読んだ）
#  59923 新春ラフフェス：「12/15 10:00発売」が2枚重なっていた＝1枚を「〇一般発売 〜1/8 23:59」（販売期間中）に
#  55864 大学ラグビー：決勝 ホスピタリティプログラム（1/10）〜1/9 23:59（販売期間中）を足す
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1213/fix_rec13.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_rec13'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    by = {e['id']: e for e in E}
    a = by[59923]['tickets']
    dup = [t for t in a if t['type'] == '一般発売（大阪 R9年 1/10公演）12/15 10:00発売']
    if len(dup) == 2 and not any('〜1/8' in t['type'] for t in a):
        t = dup[1]
        t['type'] = '〇一般発売（大阪 R9年 1/10公演）〜1/8 23:59'
        t['date'] = '2027-01-08'
        t.pop('startDate', None)
        o.write('id59923 重なり1枚 → %s\n' % t['type'])
    else:
        o.write('⚠️ id59923 形が違う（重なり %d）\n' % len(dup)); warn += 1
    b = by[55864]['tickets']
    nt = '一般発売【■[大学]全国大学選手権大会 第63回 全国大学ラグビーフットボール選手権大会 決勝 ホスピタリティプログラム】（チケットぴあ）（東京 R9年 1/10公演）〜1/9 23:59'
    if not any(t['type'] == nt for t in b):
        b.append({'type': nt, 'date': '2027-01-09'})
        o.write('id55864 足した %s\n' % nt)
    else:
        o.write('⚠️ id55864 もうある\n'); warn += 1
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
    io.open('tmp/x1213/msg_fix_rec13.txt', 'w', encoding='utf-8').write(
        '12/13 夜（commit だけ）：昼のぴあ照合の抜け2件をぴあのページどおりに＝59923 新春ラフフェス（重なっていた発売前の枠1枚を販売中の「〇一般発売 〜1/8」に）・55864 大学ラグビー（決勝 ホスピタリティ 〜1/9 を足した）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n')
    o.close()
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1213/msg_fix_rec13.txt', 'index.html', 'tmp/x1213/fix_rec13.py', 'tmp/x1213/fix_rec13.txt']).returncode
    io.open('tmp/x1213/fix_rec13.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
else:
    o.close()
print('ok' if ok else 'stop')
