# 12/30 昼の便＝noon29.py を写す。頭に「全体の heal の控え（13:01 に始めた --build）が書き終わるのを待って apply」を足す・push は fixes30.done か 13:45
import io, os, re
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1229/noon29.py', encoding='utf-8').read()
def rep(a, b, n=None):
    global s
    assert a in s and (n is None or s.count(a) == n), (a, s.count(a)); s = s.replace(a, b)
rep("D = 'tmp/x1229/'", "D = 'tmp/x1230/'"); rep("T = '2026-12-29'", "T = '2026-12-30'"); rep('noon29', 'noon30')
rep('datetime.date(2026, 12, 29)', 'datetime.date(2026, 12, 30)'); rep('12/29 昼', '12/30 昼'); rep('am_seq29.done', 'am_seq30.done'); rep('fixes29.done', 'fixes30.done')
rep('夜通しの集め・朝の期限切れの削除と振り分け・2枚に分かれていた同じ公演57組・今日発売の締切', '夜通しの集め（TicketDive 77件ほか）・朝の期限切れの削除と振り分け・県の埋め・今日発売の締切')
rep("W('開始')\n", '''W('開始')
ALL_OK = os.path.exists(D + 'heal_all30.ok')            # 全体の控えは、先に回した --build が終わってから（ぴあは同時に1本）
while not ALL_OK:
    time.sleep(5); ALL_OK = os.path.exists(D + 'heal_all30.ok')
''', 1)
rep("lock('noon30_heal')\ntry:\n", '''lock('noon30_heal')
try:
    ta = run(['tools/heal_stale_deadlines.py', '--apply'], 'noon30_all_apply.txt')
    union_if_blocked(ta, 'all')
    ha = run(['tmp/heal_head_compare_1805.py'], 'noon30_all_hc.txt'); W('全体 HEAD比べ %s' % (ha.strip().splitlines()[-1] if ha.strip() else '?'))
''', 1)
rep("msg('msg_noon30.txt', '", "msg('msg_noon30.txt', '全体の締切の取り直し・", 1)
compile(s, 'noon30', 'exec'); io.open('tmp/x1230/noon30.py', 'w', encoding='utf-8').write(s)
print('残り', [l[:120] for l in s.splitlines() if re.search(r'x1229|29\.done|29\.txt|12, 29|12/29 ', l)])
