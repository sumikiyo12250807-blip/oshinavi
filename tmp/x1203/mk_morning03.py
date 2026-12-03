# -*- coding: utf-8 -*-
# 12/3 朝の鎖を作る（tmp/x1202 の写し・日付は1回の置き換えで1日ずつ進める＝二重に進まない）
#  '12/2' '12/1' は後ろに数字が続かない時だけ置き換える（12/20 などを巻き込まない）
import io, os, re, py_compile, time
os.chdir('C:/Users/user/oshinavi')
S = 'tmp/x1202/'
T = 'tmp/x1203/'
os.makedirs(T + 'agent_del', exist_ok=True)
MAP = {'x1202': 'x1203', '2026-12-02': '2026-12-03', '2026-12-01': '2026-12-02',
       'dt.date(2026, 12, 2)': 'dt.date(2026, 12, 3)', 'dt.date(2026, 12, 1)': 'dt.date(2026, 12, 2)',
       '12/2': '12/3', '12/1': '12/2', 'fany_1201n': 'fany_1202n', 'bak_1202_del': 'bak_1203_del'}
NAMES = r'(apply|heal_apply|push_am|after_push|assign|nassign|pool_fix|am_seq|ep_started|td_fix|td_gate|nogenre|msg_del|msg_heal|msg_poolfix|del_apply)02'
keys = sorted(MAP, key=len, reverse=True)
pat = re.compile('|'.join(re.escape(k) + (r'(?!\d)' if k in ('12/1', '12/2') else '') for k in keys) + '|' + NAMES)
def sub(s):
    return pat.sub(lambda m: MAP[m.group(0)] if m.group(0) in MAP else m.group(1) + '03', s)
FILES = ['morning_local.py', 'heal_y.py', 'parse_expired.py', 'agent_del/scan.py', 'del_apply.py', 'morning_chain.py', 'del_run.py',
         'heal_apply02.py', 'apply02.py', 'pool_fix02.py', 'ep_started02.py', 'push_am02.py', 'assign02.py',
         'after_push02.py', 'am_seq02.py']
for f in FILES:
    s = sub(io.open(S + f, encoding='utf-8').read())
    io.open(T + f.replace('02.py', '03.py'), 'w', encoding='utf-8').write(s)
p = T + 'push_am03.py'
s = io.open(p, encoding='utf-8').read()
a = s.index("msg = ('12/3 朝の push"); b = s.index("'Co-Authored-By", a)
s = s[:a] + ("msg = ('12/3 朝の push（今日1回目）＝夜通し（ぴあ発売中・受付中の未登録 42・TicketDive 82・吉本の新しい公演＝新着／県の欄33件48枠）・"
             "e+ の発売日を過ぎた枠の締切・期限切れの削除・昨日 12/2 発売のぴあの締切・新着の吉本の枠と出演者の直し"
             "（今朝の振り分けは夜の push）"
             "：prepush（畳み・会期・県・会場・欄・半角カナ・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\\n\\n'\n       ") + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)
p = T + 'assign03.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace('（夜通しの ぴあ発売前167・発売中79・TicketDive 104・吉本74 ほか・4時台にぴあが保守中で照合できなかった 358件）', '（夜通しの ぴあ発売中・受付中 42・TicketDive 82・吉本 ほか）')
io.open(p, 'w', encoding='utf-8').write(s)
for f in sorted(os.listdir(T)) + ['agent_del/scan.py']:
    p = T + f
    if not f.endswith('.py') or not os.path.isfile(p) or f.startswith('mk_'):
        continue
    t = io.open(p, encoding='utf-8').read()
    py_compile.compile(p, doraise=True)
    left = re.findall(r'x1202|fany_1201n|bak_1202|(?:apply|push_am|after_push|assign|pool_fix|am_seq|ep_started|nogenre)02|12/1(?!\d)', t)
    print(f, left)
print('fany_1202n', os.path.exists('tmp/fany_1202n.json'))
print('lock', os.path.exists('tmp/x1112/index.lock'))
print(time.strftime('%H:%M'))
print('ok')
