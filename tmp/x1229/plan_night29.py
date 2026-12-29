# -*- coding: utf-8 -*-
# 夜通しの予定表を plan.md の先頭に書く＋TicketDive の段の記録の番号を今の会話に → 記録（push しない）
import io, os, py_compile, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
T = 'tmp/x1229/'
p = T + 'overnight_1229.py'
s = io.open(p, encoding='utf-8').read()
a = '''.replace("'--max-events', '100', ", "")'''
b = '''.replace('session_01FQDm49rD7q2gjXkwe7Vtd3', 'session_01FQDm4A3QKjwD29cH32GgWb')'''
if b not in s:
    assert s.count(a) == 1
    s = s.replace(a, a + b)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
py_compile.compile(p, doraise=True)
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
n, w = len(E), sum(1 for e in E if e.get('genre') == 'new')
t = '''- 🌙 **12/29 夜通しの予定表**（鎖 tmp/x1229/night_chain29.py・記録 night_chain29.txt・**まだ起こしていない＝12/30 0:33 の目覚ましで1本だけ**・見回り 2:37／5:17・push なし・20:30 台のカード %d・新着 %d）
  - 昨夜の反省＝ぴあの集めが 4:21 からメンテナンス明け（火・水 2:30〜5:30）を待って 6:10 で時間切れ・候補30件が入らなかった → 今夜はぴあを先頭に。2:20 までに入れなかったぴあの段は鎖が 5:35〜6:00 に自分で拾う・それも過ぎたら「朝に渡す」と記録に出る
  - ① ぴあ：今日発売の締切 → 取りこぼし14枚（693 高中正義が先頭）と寄せた分の照合 rest29 sweep → 発売前 → 発売中・受付中 → 買える枠0 → 全体の締切 rest29 all
  - ② イープラスの公演の抜け3枚 tour_add29（6950・43610・44639）→ 楽天 → こくちーず（30分で切り上げ）→ 松竹・宝塚・チケットボード・ラグビー・チケットペイ・TIGET・Bリーグ・CoRich → FANY → イープラスの出演者ページと TicketDive → 県を写す
''' % (n, w)
q = io.open('plan.md', encoding='utf-8', newline='').read()
if '12/29 夜通しの予定表' not in q:
    i = q.index('\n') + 1
    io.open('plan.md', 'w', encoding='utf-8', newline='').write(q[:i] + t + q[i:])
io.open(T + 'msg_night_plan29.txt', 'w', encoding='utf-8').write('''12/29 夜通しの支度（まだ起こしていない・0:33 に1本）：ぴあの段をメンテナンスの前に寄せ、入れなかった段は 5:35 から拾う鎖に組みなおした・昼の残り（取りこぼし14枚・照合・イープラスの抜け3枚）を入れた・plan.md に予定表

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
fs = ['plan.md'] + [T + f for f in ('mk_night29.py', 'plan_night29.py', 'mk_night_auto.txt', 'night_1229.py', 'overnight_1229.py', 'night_collect29.py', 'night_onsale29.py', 'night_fany29.py', 'night_chain29.py', 'night_more29.py', 'ov_night29.py', 'corich29.py', 'night_extra29.py', 'zero_night29.py', 'pref29n.py', 'rest29.py', 'day/tour_add29.py', 'day/tour_report29.txt')]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', T + 'msg_night_plan29.txt'] + fs, capture_output=True, text=True, encoding='utf-8', errors='replace')
print('カード', n, '新着', w, 'commit rc', r.returncode, r.stdout[-300:], r.stderr[-300:])
