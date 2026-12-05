# -*- coding: utf-8 -*-
# 12/5 夜：今日発売で締切の無いぴあの枠を、ぴあの今のページどおりに（係が tmp/x1205/gate_today_peek.txt から決めた gate_today_plan.json）
#  soldout＝売り切れの印（予定枚数終了）・飛び先が無ければぴあの行の飛び先を入れる
#  deadline＝締切を入れる（type の「M/D HH:MM発売」を「〜M/D HH:MM」に・date を締切の日に）
#  unsure（36751 蝶の如し 山形）は触らない
import io, os, sys, time, json, subprocess, datetime
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-05'
LK = 'tmp/x1112/index.lock'
plan = json.load(io.open('tmp/x1205/gate_today_plan.json', encoding='utf-8'))
o = io.open('tmp/x1205/fix_today05.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1205'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    by = {e['id']: e for e in E}
    for p in plan:
        if p['action'] not in ('soldout', 'deadline'):
            o.write('— 触らない id%d %s（%s）\n' % (p['id'], p['type'], p['why']))
            continue
        r = [t for t in by[p['id']]['tickets'] if t['type'] == p['type']]
        if len(r) != 1:
            o.write('⚠️ id%d 見つからない %s\n' % (p['id'], p['type'])); warn += 1
            continue
        t = r[0]
        if not t.get('url'):
            t['url'] = p['url']
        if p['action'] == 'soldout':
            t['soldout'] = True; t['soldoutSince'] = T
            o.write('id%d 売り切れの印 %s\n' % (p['id'], t['type']))
        else:
            d = datetime.datetime.strptime(p['deadline'], '%Y-%m-%d %H:%M')
            i = t['type'].rfind('）')
            t['type'] = t['type'][:i + 1] + '〜%d/%d %s' % (d.month, d.day, d.strftime('%H:%M'))
            t['date'] = d.strftime('%Y-%m-%d')
            o.write('id%d 締切 → %s date=%s\n' % (p['id'], t['type'], t['date']))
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
r4 = subprocess.run([sys.executable, 'tools/gate_today_started.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('gate_today rc=%d\n%s\n' % (r4.returncode, r4.stdout[-1500:]))
ok = '描画失敗0' in r.stdout and warn == 0 and '枠が消えたエントリ 0件' in r3.stdout
o.write('ok=%s\n' % ok)
o.flush()
if ok:
    io.open('tmp/x1205/msg_fix_today05.txt', 'w', encoding='utf-8').write(
        '12/5 夜（commit だけ）：今日発売で締切の無いぴあの枠をぴあのページどおりに＝売り切れの印 23枠（森高千里 長崎 電子・佐野元春・家入レオ 福岡・山里亮太の140 広島・福山雅治・VULFPECK ほか）・締切 2枠（27049 ALTI ベートーヴェン 〜2028/3/8・58999 新日本プロレス大阪 〜2/19）・36751 蝶の如し 山形はぴあに行が無く触らない・描画失敗0・HEAD比べ 消えた0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    o.close()
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1205/msg_fix_today05.txt', 'index.html', 'tmp/x1205/fix_today05.py', 'tmp/x1205/fix_today05.txt',
                         'tmp/x1205/gate_today_plan.json', 'tmp/x1205/gate_today_peek.py']).returncode
    io.open('tmp/x1205/fix_today05.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
else:
    o.close()
print('ok' if ok else 'stop')
