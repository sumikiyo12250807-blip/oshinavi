# -*- coding: utf-8 -*-
# 12/3 の夜の便の道具を 12/4 用に写す（日付・置き場・ファイル名だけ替える）＋ 🆕12/4 すちこ「いっぱい集めてきて　いろんなところから」
#   ＝鎖の FANY のあとに night_more04.py（新しい売り場5つ＝11/25 から鎖から抜けていた・CoRich の集め直し＝12/2 に1回きり）を足す
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1203/', 'tmp/x1204/'
M = {'night_1203.py': 'night_1204.py', 'push_pm03.py': 'push_pm04.py', 'night_collect03.py': 'night_collect04.py',
     'night_onsale03.py': 'night_onsale04.py', 'overnight_1203.py': 'overnight_1204.py', 'night_fany03.py': 'night_fany04.py',
     'pref03n.py': 'pref04n.py', 'night_chain03.py': 'night_chain04.py'}
log = []
for a, b in M.items():
    s = io.open(S + a, encoding='utf-8').read()
    s = s.replace('tmp/x1203/', T)
    s = s.replace('night_word21', 'night_word22').replace('tmp/x1202/night_word20/', 'tmp/x1203/night_word21/')
    s = s.replace('fany_1203n', 'fany_1204n').replace("'--from', '2026-12-04'", "'--from', '2026-12-05'")
    s = s.replace('night_collect03', 'night_collect04').replace('night_onsale03', 'night_onsale04').replace('night_fany03', 'night_fany04')
    s = s.replace('night_1203', 'night_1204').replace('push_pm03', 'push_pm04').replace('overnight_1203', 'overnight_1204').replace('pref03n', 'pref04n').replace('night_chain03', 'night_chain04')
    s = s.replace('wait_noon03', 'wait_noon04').replace('night03p', 'night04p').replace("'night03'", "'night04'").replace('msg_night03p', 'msg_night04p')
    s = s.replace('fany_built33', 'fany_built43').replace('fany_inject_dry33', 'fany_inject_dry43').replace('fany_inject_apply33', 'fany_inject_apply43').replace('night_fany33', 'night_fany43')
    s = s.replace("'2026-12-03'", "'2026-12-04'").replace('12/3 ', '12/4 ').replace('（十一周目）', '（十二周目）')
    if a == 'night_1203.py':
        s = s.replace('_dt.datetime(2026, 12, 3, 22, 5)', '_dt.datetime(2026, 12, 4, 22, 5)')
    if a == 'night_chain03.py':
        s = s.replace("'night_fany04.py', 'pref04n.py'", "'night_fany04.py', 'night_more04.py', 'pref04n.py'")
        assert 'night_more04.py' in s, '鎖に night_more04 が入らない'
    if a == 'push_pm03.py':
        s = re.sub(r"msg = \('12/4 夜の push.*?\\n\\n'", "msg = ('12/4 夜の push（今日2回目）＝昼の便（今日発売のぴあ 66件の締切・e+ heal_eplus_started・e+ の締切ずれ・e+ ツアーの抜けの番人・ぴあの見直し 組1）・抜き打ち30件の直し（FANY の出演者・e+ の楽器の名前）・カード 57031 五嶋みどりの公演名・X 準備・今日発売のぴあの締切を公開：prepush（畳み・会期・県・会場・欄・二重登録・今日発売の締切なし・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\\\\n\\\\n'", s, flags=re.S)
        assert '12/4 夜の push（今日2回目）＝昼の便（今日発売のぴあ 66件' in s, 'push の文が替わらない'
    left = re.findall(r'x1203|12/3 |2026-12-03|night03|_1203', s)
    log.append('%s → %s 残り %r' % (a, b, left))
    io.open(T + b, 'w', encoding='utf-8').write(s)
io.open(T + 'mk_night04.txt', 'w', encoding='utf-8').write('\n'.join(log))
