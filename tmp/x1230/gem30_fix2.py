# 74231 の日付指定のうち、日時指定と同じ日の6枠に入場の時刻 15:00 → 照合 → plan.md → commit（push しない）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; W = 'tmp/x1230/gem30_ep/'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr[-300:]
T15 = {x['u'] for x in json.load(io.open(W + 'x3_dates.json', encoding='utf-8')) if x['ld'][0]['time'] == '15:00'}
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gem30_fix2'); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); n = 0
    for e in E:
        if e['id'] == 74231:
            for t in e['tickets']:
                if t['url'] in T15: t['type'] = re.sub(r'(\d+/\d+)公演）', r'\1 15:00公演）', t['type']); n += 1
    assert n == 6, n
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]; assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
rc, o = run(['node', 'tools/gate_badge_render.js']); print('画面', rc, o.strip()[-120:])
r2, q = run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '65933,69486,69485,6408,66622,74230,74231,74232']); print('照合', r2, q.strip()[-400:])
nw = sum(e['genre'] == 'new' for e in E)
if rc == 0 and r2 == 0:
    p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; k = '- ✅ 12/29 Gemini の日替わり（火曜 アイドル）'; assert s.count(k) == 1
    add = ('- ✅ 12/30 Gemini の日替わり（水曜 YouTuber）＝「最」ライブツアー（67874）はもう載っている ▶ 新着へ3枚＝74230 優里ちゃんねる THE NEXT（1/12・1/13 先着の受付中）・74231 X物語展（holoX・1/3〜1/22・92枠）・74232 スカイピース 愛知 5/1 ▶ イープラスの受付を足した＝スカイピース 65933 北海道・69486 静岡・69485 兵庫／6408 国際バレエアカデミア／66622 東京女子管弦楽団 ▶ スカイピースの東京 4/17・新潟 5/23 はイープラスにいま開いている受付なし（東京のカードはまだない）'
           ' ▶ 道具の穴＝eplus_harvest build は、同じ番号で名前の違う券（<日時指定>と<日付指定>）の片方しか読まない → 出演者の一覧から拾う形 tmp/x1230/gem30e.py ▶ カード %d・新着 %d・12/31 9:13 の目覚ましは入れた' % (len(E), nw)) + nl
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(k, add + k))
    io.open(W + 'msg_fix.txt', 'w', encoding='utf-8').write('12/30（commit だけ・公開は昼）：Gemini の日替わり（水曜 YouTuber）＝スカイピースの愛知を新着へ・北海道／静岡／兵庫にイープラスの受付・X物語展に日付指定20日分（会期 1/22 まで）・優里 THE NEXT の出演者・6408／66622 にイープラスの受付\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    print('commit', run([sys.executable, 'tmp/x1112/commit.py', W + 'msg_fix.txt', 'index.html', 'plan.md', 'tmp/x1230/gem30.py', 'tmp/x1230/gem30b.py', 'tmp/x1230/gem30_add.py', 'tmp/x1230/gem30e.py', 'tmp/x1230/gem30_fix.py', 'tmp/x1230/gem30_fix2.py', '.claude/state/alarms_20261230.txt'])[0], 'カード', len(E), '新着', nw, time.strftime('%H:%M'))
