# 配信の視聴券3枠を足す（ぴあのまとめページにあるのに載っていなかった）→ 番人 → 引き継ぎ → commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
U = 'https://t.pia.jp/pia/event/event.do?eventCd='
ADD = {66023: ('一般発売【視聴券】【動画配信】（全国 R9年 1/11〜1/25公演）〜1/25 10:00', '2027-01-25', '2690497'),
       66512: ('一般発売【視聴券】【動画配信】（全国 R9年 1/15〜1/29公演）〜1/29 15:30', '2027-01-29', '2690501'),
       71482: ('一般発売【動画配信】（全国 R9年 1/12〜1/26公演）〜1/26 22:00', '2027-01-26', '2693686')}
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'haishin3'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); by = {e['id']: e for e in E}
    for i in (5565, 53890, 21843): print('見本', i, by[i]['dateLabel'], by[i].get('venue'), by[i].get('prefecture'), by[i].get('endDate'))
    for i, (ty, d, cd) in ADD.items():
        e = by[i]; assert '〜' not in e['dateLabel'] and '動画配信は' in e['dateLabel']
        e['date'] = d; h, r = e['dateLabel'].split(' ', 1); w = '日月火水木金土'[time.strptime(d, '%Y-%m-%d').tm_wday - 6]; e['dateLabel'] = '%s〜2027年1月%d日(%s) %s' % (h, int(d[-2:]), w, r); print(i, e['dateLabel'])
    new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E); io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8'); ok = True
for c in ([sys.executable, 'tools/reconcile_pia.py', '--ids', '66023,66512,71482'], ['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_dup_cards.py']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('rc', r.returncode, r.stdout[-1300:], r.stderr[-300:]); ok &= r.returncode == 0 and 'MISSING ぴあ' not in r.stdout
assert ok
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
def rep(x, y):
    global s
    assert s.count(x) == 1, x; s = s.replace(x, y)
rep('▶ 残りは「一部」23組と、番人 gate_dup_cards にこの形を足すこと', '／番人 gate_dup_cards に「同じ公演の2枚かも」の知らせを足した → 見つかった25組も1枚に（merge25.py・pair33.txt）・配信の視聴券3枠を足した（66023・66512・71482）▶ 残り＝58993←57639 SCORE!!（57639 が記事につながるので触っていない・記事の番号を見てから）・62086←68864 Hi-Fi Un!corn（まとめページに番号がない）・朝の「一部」のうち番人に出ない分')
rep('・独立の確かめ中 ▶ 残り＝指摘を直して mk_sns0102.py → ページを出す（sns0102pub/index.html）→ 書き出しのあと', '・独立の確かめ 誤り0（売り場14件/14件）＝15:17 に作り直さない・ページ https://claude.ai/artifact/RfAgjCSimtc9UbjTrWfdqY ▶ 残り＝書き出しのあと')
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = 'tmp/x1229/msg_merge25.txt'
io.open(m, 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：同じ公演が2枚に分かれていた25組を1枚に（枠は残した）・番人 gate_dup_cards にこの形の知らせを足した・配信の視聴券3枠を足した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, 'tools/gate_dup_cards.py', 'logs/removed_2026-12-29.md', 'tmp/x1229/merge25.py', 'tmp/x1229/pair33.py', 'tmp/x1229/pair33.txt', 'tmp/x1229/add_haishin3.py']); print(io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-500:])
