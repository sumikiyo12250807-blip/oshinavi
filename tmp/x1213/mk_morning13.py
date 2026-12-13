# -*- coding: utf-8 -*-
# 12/13 朝の鎖を作る（tmp/x1212 の写し・日付は1回の置き換えで1日ずつ進める）
#  朝は commit だけ（push は昼 13:30〜14:00）＝push_am12 は既に commit だけの形
#  夜通しの鎖は FANY のあと「ほかの売り場7つ＋CoRich（ぴあを使わない・3〜4時間）」が残る
#   ＝night_fany12.cdone（FANY まで済み）を待って朝の鎖を走らせる（ぴあは朝の鎖だけ・同時に重いのは2本まで）
import io, os, re, py_compile, time
os.chdir('C:/Users/user/oshinavi')
S = 'tmp/x1212/'
T = 'tmp/x1213/'
os.makedirs(T + 'agent_del', exist_ok=True)
MAP = {'x1212': 'x1213', '2026-12-12': '2026-12-13', '2026-12-11': '2026-12-12',
       'dt.date(2026, 12, 12)': 'dt.date(2026, 12, 13)', 'dt.date(2026, 12, 11)': 'dt.date(2026, 12, 12)',
       '12/12': '12/13', '12/11': '12/12', 'bak_1212_del': 'bak_1213_del'}
NAMES = r'(apply|heal_apply|push_am|after_push|assign|nassign|pool_fix|am_seq|ep_started|td_fix|td_gate|nogenre|msg_del|msg_heal|msg_poolfix|del_apply)12'
keys = sorted(MAP, key=len, reverse=True)
pat = re.compile('|'.join(re.escape(k) + (r'(?!\d)' if k in ('12/11', '12/12') else '') for k in keys) + '|' + NAMES)
def sub(s):
    return pat.sub(lambda m: MAP[m.group(0)] if m.group(0) in MAP else m.group(1) + '13', s)
FILES = ['morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py', 'morning_chain.py', 'del_run.py',
         'heal_apply12.py', 'apply12.py', 'pool_fix12.py', 'ep_started12.py', 'push_am12.py', 'assign12.py',
         'after_push12.py', 'am_seq12.py']
o = io.open(T + 'mk_morning13.txt', 'w', encoding='utf-8')
for f in FILES:
    if not os.path.exists(S + f):
        o.write('無い %s\n' % f); continue
    s = sub(io.open(S + f, encoding='utf-8').read())
    io.open(T + f.replace('12.py', '13.py'), 'w', encoding='utf-8').write(s)
io.open(T + 'morning_go13.py', 'w', encoding='utf-8').write(
    "# -*- coding: utf-8 -*-\n# 夜通しの鎖の FANY まで（night_fany12.cdone）を待って朝の鎖 → am_seq13（残りの売り場7つ＋CoRich はぴあを使わない＝並んで回ってよい）\n"
    "import os, subprocess, sys, time\nos.chdir('C:/Users/user/oshinavi')\n"
    "while not (os.path.exists('tmp/x1212/night_fany12.cdone') or os.path.exists('tmp/x1212/night_chain12.done')):\n    time.sleep(20)\n"
    "env = dict(os.environ, PYTHONIOENCODING='utf-8')\n"
    "subprocess.run([sys.executable, 'tmp/x1213/morning_chain.py'], env=env)\n"
    "subprocess.run([sys.executable, 'tmp/x1213/am_seq13.py'], env=env)\n")
for f in sorted(os.listdir(T)) + ['agent_del/scan.py']:
    p = T + f
    if not f.endswith('.py') or not os.path.isfile(p) or f.startswith('mk_'):
        continue
    t = io.open(p, encoding='utf-8').read()
    try:
        py_compile.compile(p, doraise=True)
    except Exception as e:
        o.write('コンパイル失敗 %s %s\n' % (f, e))
    left = re.findall(r'x1212(?!/night)|bak_1212|(?:apply|push_am|after_push|assign|pool_fix|am_seq|ep_started|nogenre)12|12/11(?!\d)|git.*push', t)
    o.write('%s %s\n' % (f, left))
o.write('lock %s\n' % os.path.exists('tmp/x1112/index.lock'))
o.write(time.strftime('%H:%M') + '\nok\n')
o.close()
