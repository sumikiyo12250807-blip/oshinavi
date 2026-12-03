# -*- coding: utf-8 -*-
# 12/2 の夜の便の道具を 12/3 用に写す（日付・置き場・ファイル名だけ替える）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1202/', 'tmp/x1203/'
M = {'night_1202.py': 'night_1203.py', 'push_pm02.py': 'push_pm03.py', 'night_collect02.py': 'night_collect03.py',
     'night_onsale02.py': 'night_onsale03.py', 'overnight_1202.py': 'overnight_1203.py', 'night_fany02.py': 'night_fany03.py',
     'pref02n.py': 'pref03n.py', 'night_chain02.py': 'night_chain03.py'}
log = []
for a, b in M.items():
    s = io.open(S + a, encoding='utf-8').read()
    s = s.replace('tmp/x1202/', T)
    s = s.replace('night_word20', 'night_word21').replace('tmp/x1201/night_word19/', 'tmp/x1202/night_word20/')
    s = s.replace('fany_1202n', 'fany_1203n').replace("'--from', '2026-12-03'", "'--from', '2026-12-04'")
    s = s.replace('night_collect02', 'night_collect03').replace('night_onsale02', 'night_onsale03').replace('night_fany02', 'night_fany03')
    s = s.replace('night_1202', 'night_1203').replace('push_pm02', 'push_pm03').replace('overnight_1202', 'overnight_1203').replace('pref02n', 'pref03n').replace('night_chain02', 'night_chain03')
    s = s.replace('wait_noon02', 'wait_noon03').replace('night02p', 'night03p').replace("'night02'", "'night03'").replace('msg_night02p', 'msg_night03p')
    s = s.replace('fany_built23', 'fany_built33').replace('fany_inject_dry23', 'fany_inject_dry33').replace('fany_inject_apply23', 'fany_inject_apply33').replace('night_fany23', 'night_fany33')
    s = s.replace("'2026-12-02'", "'2026-12-03'").replace('12/2 ', '12/3 ').replace('（十周目）', '（十一周目）')
    if a == 'night_1202.py':
        s = s.replace('_dt.datetime(2026, 12, 2, 22, 5)', '_dt.datetime(2026, 12, 3, 22, 5)')
    if a == 'night_chain02.py':
        s = s.replace("('art02/publish3.py', 'night_1203.py'", "('night_1203.py'").replace("'wait_noon03.py', ", '')
    if a == 'push_pm02.py':
        s = re.sub(r"msg = \('12/3 夜の push.*?\\n\\n'", "msg = ('12/3 夜の push（今日2回目）＝昼の便（今日発売のぴあ 45件・e+ の締切ずれ・e+ ツアーの抜けの番人・ぴあの見直し 組0 83件）・TicketDive 199件・隠れ枠ヒール全件・記事3本（しずる・木村家・ソッリマ＝すちこ「オッケー」）・X のぴあ総ざらいの抜け（新着6件・東西狂言会にぴあの枠）・今日発売のぴあの締切を公開：prepush（畳み・会期・県・会場・欄・二重登録・今日発売の締切なし・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\\\\n\\\\n'", s, flags=re.S)  # 12/3 夜：置き換え側の \\n は re.sub で本物の改行になり push が文法エラーで止まった＝\\\\n にする
    left = re.findall(r'x1202|12/2 |2026-12-02|night02|_1202', s)
    log.append('%s → %s 残り %r' % (a, b, left))
    io.open(T + b, 'w', encoding='utf-8').write(s)
io.open(T + 'mk_night03.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
