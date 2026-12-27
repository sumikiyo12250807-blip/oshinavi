# -*- coding: utf-8 -*-
# 12/27 ネオゼロキ：同じ公演の2枚（29446・69555）を1枚に。公式（event.neo-porte.jp/2026-event/duel/）を画面で読んだ値：
#   一般発売（先着）12/5 12:00〜開演30分前（＝12/28 17:30・ぴあの照合も一致）／配信チケット 12/5 12:00〜2027/1/27 22:00・見られるのは 1/27 23:59 まで
import io, os, sys, json, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
OFF = 'https://event.neo-porte.jp/2026-event/duel/'
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gem_put27'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    io.open('index.html.bak_1227_del69555', 'w', encoding='utf-8', newline='').write(text)
    comp = C.is_compact(text)
    E = C.load(text)
    n0 = len(E)
    by = {e['id']: e for e in E}
    a, b = by[29446], by[69555]
    for k in ('artist', 'name', 'date', 'venue', 'genre'):
        assert a[k] == b[k], k
    assert len(a['tickets']) == 1 and len(b['tickets']) == 1 and '〜12/28 17:30' in a['tickets'][0]['type']
    a['links']['official'] = OFF
    a['tickets'][0]['url'] = a['links']['pia']
    a['tickets'].append({'type': '配信チケット【動画配信】（全国 12/28〜R9年 1/27公演）〜1/27 22:00', 'date': '2027-01-27', 'startDate': '2026-12-05', 'url': OFF})
    a['date'] = '2027-01-27'
    a['dateLabel'] = '2026年12月28日(月) 東京 TACHIKAWA STAGE GARDEN ／ 動画配信 〜2027年1月27日(水)'
    a['verifiedAt'] = '2026-12-27'
    E = [e for e in E if e['id'] != 69555]
    s, t, _ = C.locate(text)
    text = text[:s] + C.dump(E, comp, '\r\n') + text[t:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('カード', n0, '→', len(E))
with io.open('logs/removed_2026-12-27.md', 'a', encoding='utf-8') as f:
    f.write('\n## 12/27 朝 同じ公演の2枚を1枚に（29446 に寄せた・公式と照合）\n- id=69555 ネオゼロキ Event 2026「Duel」（公演 2026-12-28）→ id=29446\n  - %s\n  - https://w.pia.jp/t/neozeroki-duel/\n' % OFF)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tmp/heal_head_compare_1805.py'],
          [sys.executable, 'tools/gate_fields.py', '--ids', '29446'], [sys.executable, 'tools/reconcile_pia.py', '--ids', '29446']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('##', c[1], 'rc', r.returncode, (r.stdout + r.stderr).strip()[-900:])
h = io.open('index.html', encoding='utf-8', newline='').read()
print('CRCRLF', h.count('\r\r\n'), '69555 の残り', h.count('69555'))
io.open('tmp/x1227/msg_gem27.txt', 'w', encoding='utf-8').write(
 '12/27 朝（commit だけ・昼の push で公開）：Gemini の日替わり（VTuber）を公式で確かめた＝ネオゼロキ Duel の2枚を1枚に（29446）・一般発売の締切を公式どおり 12/28 17:30・配信チケット（〜1/27 22:00）を足した／雪花ラミィほかは取り扱わない売り場だけなので載せない\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n')
