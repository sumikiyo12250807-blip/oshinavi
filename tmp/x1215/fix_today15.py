# -*- coding: utf-8 -*-
# 12/15 昼：今日発売の番人に出たぴあの8枠を、ぴあの今のページどおりに（tmp/x1215/gate_today_peek.txt → gate_today_plan.json）
#  soldout＝売り切れの印（予定枚数終了）・deadline＝締切を入れる（type の「M/D HH:MM発売」を「〜M/D HH:MM」に・date を締切の日に）
import io, os, sys, time, json, subprocess, datetime
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-15'
LK = 'tmp/x1112/index.lock'
plan = json.load(io.open('tmp/x1215/gate_today_plan.json', encoding='utf-8'))
o = io.open('tmp/x1215/fix_today15.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1215'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    E = C.load(text)
    by = {e['id']: e for e in E}
    for p in plan:
        r = [t for t in by[p['id']]['tickets'] if t['type'] == p['type']]
        if len(r) != 1:
            o.write('⚠️ id%d 見つからない %s\n' % (p['id'], p['type'])); warn += 1
            continue
        t = r[0]
        if not t.get('url') and p.get('url'):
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
    o.write('--- id59923 の枠ぜんぶ\n')
    for t in by[59923]['tickets']:
        o.write('  %s | %s~%s | %s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url')))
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
    io.open('tmp/x1215/msg_fix_today15.txt', 'w', encoding='utf-8').write(
        '12/15 昼（昼の push に乗る）：今日発売の番人に出たぴあの8枠をぴあのページどおりに＝予定枚数終了の売り切れの印 5（51549／61872 宮田大・福間洸太朗 プリセール・64183 人生を変えたコント 舞台挨拶 3館）／締切 3（55879 珠光茶会 親子で大茶盛 〜2/3・子ども茶道教室 〜2/4・59923 新春ラフフェス 〜1/8）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AFCysuLxkvmeZubGp\n')
    o.close()
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1215/msg_fix_today15.txt', 'index.html', 'tmp/x1215/fix_today15.py', 'tmp/x1215/fix_today15.txt',
                         'tmp/x1215/gate_today_plan.json']).returncode
    io.open('tmp/x1215/fix_today15.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
else:
    o.close()
print('ok' if ok else 'stop')
