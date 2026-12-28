import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1228/'; LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s)
    e = next(e for e in E if e['id'] == 73671); assert 'CAMELLyear' in e['name']
    e['dateLabel'] = '2027年1月8日(金)〜2027年1月21日(木) 配信'; e['venue'] = '動画配信（1/8 16:00〜1/21 23:59・ファンクラブのマイページで視聴）'
    a, b, _ = C.locate(s); s = s[:a] + C.dump(E, True) + s[b:]; assert '\r\r\n' not in s
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
finally: os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-200:])
g = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print('gate_fields', g.returncode, [l for l in g.stdout.splitlines() if l.startswith('  P ') or '集計' in l])
if r.returncode == 0 and '描画失敗0' in r.stdout and g.returncode == 0:
    io.open(D + 'msg_ochan.txt', 'w', encoding='utf-8').write('12/28 昼すぎ（commit だけ・夜の push で公開）：おっちゃんのお知らせ4件＝カラフルピーチ 武道館・斉藤朱夏 ツアー・つばきファクトリー配信のカードを足し、佐藤竹善 73612 にファンクラブ先行 2次・3次\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48PYyMDuo3e4L16PmC\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_ochan.txt', 'index.html', 'logs/assigned_2026-12-28.md', D + 'ochan_add.py', D + 'ochan_fc.py', D + 'ochan_fix.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('commit', c.returncode, (c.stdout + c.stderr)[-300:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %ad %s'], capture_output=True, text=True, encoding='utf-8').stdout)
