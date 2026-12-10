# -*- coding: utf-8 -*-
# 12/10 夜：18:00 発売で締切の無いぴあの枠に、ぴあの今のページどおりの締切と飛び先を入れる（gate_today_peek2.txt → gate_today_plan2.json）
#  名前が変わるだけなので HEAD比べの「消えた」は数えず、枠の数が変わらないことを自分で確かめる
import io, os, sys, time, json, subprocess, datetime
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
plan = json.load(io.open('tmp/x1210/gate_today_plan2.json', encoding='utf-8'))
o = io.open('tmp/x1210/fix_today10b.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1210b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    by = {e['id']: e for e in E}
    n0 = {p['id']: len(by[p['id']]['tickets']) for p in plan}
    for p in plan:
        r = [t for t in by[p['id']]['tickets'] if t['type'] == p['type']]
        if len(r) != 1:
            o.write('⚠️ id%d 見つからない %s\n' % (p['id'], p['type'])); warn += 1
            continue
        t = r[0]
        if not t.get('url'):
            t['url'] = p['url']
        d = datetime.datetime.strptime(p['deadline'], '%Y-%m-%d %H:%M')
        i = t['type'].rfind('）')
        t['type'] = t['type'][:i + 1] + '〜%d/%d %s' % (d.month, d.day, d.strftime('%H:%M'))
        t['date'] = d.strftime('%Y-%m-%d')
        o.write('id%d 締切 → %s date=%s url=%s\n' % (p['id'], t['type'], t['date'], t['url']))
    for k, v in n0.items():
        if len(by[k]['tickets']) != v:
            o.write('⚠️ id%d 枠の数が変わった %d→%d\n' % (k, v, len(by[k]['tickets']))); warn += 1
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == crlf0 == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
r4 = subprocess.run([sys.executable, 'tools/gate_today_started.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('gate_today rc=%d\n%s\n' % (r4.returncode, r4.stdout[-1500:]))
ok = '描画失敗0' in r.stdout and warn == 0
o.write('ok=%s\n' % ok)
o.flush()
if ok:
    io.open('tmp/x1210/msg_fix_today10b.txt', 'w', encoding='utf-8').write(
        '12/10 夜（commit だけ・夜の push に乗る）：18:00 発売で締切の無いぴあの枠6つに、ぴあのページどおりの締切と飛び先＝岡本知高 響宴 poco会員先行 〜12/13 23:59（47982・65972）・Wリーグ 大田区大会 一般／一般（FC） 〜3/7 23:59（62053）・立川大会 〜3/13 23:59（62054）・枠の数は変わらず・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    o.close()
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1210/msg_fix_today10b.txt', 'index.html', 'tmp/x1210/fix_today10b.py', 'tmp/x1210/fix_today10b.txt',
                         'tmp/x1210/gate_today_plan2.json', 'tmp/x1210/gate_today_peek2.py', 'tmp/x1210/gate_today_peek2.txt']).returncode
    io.open('tmp/x1210/fix_today10b.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
else:
    o.close()
print('ok' if ok else 'stop')
