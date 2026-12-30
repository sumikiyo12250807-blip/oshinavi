# 12/30 春畑道哉：イープラスのカード 42978（大阪）に、同じツアーの北海道 2/28 の一般発売（先着 1/9 10:00〜2/27 18:00）を足す → 番人 → e+ 照合 → commit（push しない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
U = 'https://eplus.jp/sf/detail/0005170001-P0030051P021001'
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr[-300:]
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_haru'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); B = {e['id']: e for e in E}
    e = B[42978]; assert e['artist'] == '春畑道哉' and len(e['tickets']) == 1 and U not in str(e)
    e['tickets'].append({'type': '先着一般発売（北海道 R9年 2/28公演）1/9 10:00発売', 'date': '2027-02-27', 'startDate': '2027-01-09', 'url': U})
    e['date'] = '2027-02-28'; e['dateLabel'] = '2027年2月19日(金)〜2027年2月28日(日) 大阪・北海道'; e['prefecture'] = '大阪・北海道'
    e['venue'] = '全国ツアー（Zepp Namba(OSAKA)／Zepp Sapporo）'
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]; assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
rc, o = run(['node', 'tools/gate_badge_render.js']); print('画面', rc, o.strip()[-150:])
_, g = run([sys.executable, 'tools/gate_fields.py']); print('\n'.join(l for l in g.splitlines() if l.startswith('=== 集計') or re.match(r'  (?:[A-L]|P|S\d|N) id', l)))
r2, q = run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '42978,17228,33589,64919']); print('照合', r2, q.strip()[-1200:])
if rc == 0 and r2 == 0:
    io.open('tmp/x1230/art30/msg_haru.txt', 'w', encoding='utf-8').write('12/30（commit だけ・公開は昼）：記事の下調べで見つけた抜け＝春畑道哉 北海道 2/28 のイープラスの一般発売を足した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    print('commit', run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1230/art30/msg_haru.txt', 'index.html', 'tmp/x1230/art30/fix_haru.py']), time.strftime('%H:%M'))
