# 石若駿 24999（eventCd=2638308）は 32920（b2671422 の中身が同じ 2638308）と同じ公演・同じ枠＝32920 に寄せる
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ishiwaka'); os.close(fd); break
    except FileExistsError:
        if time.strftime('%H:%M') >= '17:20': sys.exit('鍵が空かない')
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, b, E = C.locate(s); X = {e['id']: e for e in E}; n = len(E)
    k, m = X[32920], X[24999]
    assert len(m['tickets']) == 1 and any(q['type'] == m['tickets'][0]['type'] and q['date'] == m['tickets'][0]['date'] for q in k['tickets'])
    assert (k['date'], k['venue']) == (m['date'], m['venue'])
    E = [e for e in E if e['id'] != 24999]; assert len(E) == n - 1
    s = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert '\r\r\n' not in s
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(s)
finally: os.remove(LK)
with io.open('logs/removed_2026-12-28.md', 'a', encoding='utf-8') as f:
    f.write('\n## 12/28 17時ごろ 同じ公演の重なりを1枚に（tmp/x1228/ishiwaka2.py）\n- 24999 石若駿（perc）（2027-02-11 浜離宮朝日ホール）→ 32920：同じぴあの公演 2638308・枠は 32920 に同じ物がある\n  - https://t.pia.jp/pia/event/event.do?eventCd=2638308\n')
p = io.open('plan.md', encoding='utf-8', newline='').read(); o = '▶ 残り：会場の欄の抜けで道具が読めない'
assert p.count(o) == 1
p = p.replace(o, '▶ ✅ 16:50 ぴあの12件＋24999＋32920 照合＝14枚とも一致（未照合の枠1）・24999 は 32920 と同じ公演＝1枚にした ' + o)
with io.open('plan.md', 'w', encoding='utf-8', newline='') as f: f.write(p)
with io.open('tmp/x1228/msg_ishi.txt', 'w', encoding='utf-8') as f:
    f.write('12/28 夕方（commit だけ・夜の push で公開）：石若駿 2/11 の2枚を1枚に（24999→32920・同じぴあの公演）・抜き打ちのぴあ12枚は全部一致\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48PYyMDuo3e4L16PmC\n')
print('1枚にした', n, '→', len(E))
