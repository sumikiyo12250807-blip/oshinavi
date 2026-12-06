# -*- coding: utf-8 -*-
# 12/5 の夜の便＋夜通しの道具を 12/6 用に写す（日付・置き場・ファイル名だけ替える）
#   すちこ 12/6 20:5x「また夜の収集が入ってないわよ」＝鎖は night_1206 → push_pm06 → 集め（0:30 から）→ FANY → 新しい売り場＋CoRich → 県
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, T = 'tmp/x1205/', 'tmp/x1206/'
M = {'night_1205.py': 'night_1206.py', 'push_pm05.py': 'push_pm06.py', 'night_collect05.py': 'night_collect06.py',
     'night_onsale05.py': 'night_onsale06.py', 'overnight_1205.py': 'overnight_1206.py', 'night_fany05.py': 'night_fany06.py',
     'pref05n.py': 'pref06n.py', 'night_chain05.py': 'night_chain06.py', 'night_more05.py': 'night_more06.py',
     'ov_night05.py': 'ov_night06.py', 'corich05.py': 'corich06.py'}
log = []
for a, b in M.items():
    if not os.path.exists(S + a):
        log.append('%s 無い' % a); continue
    s = io.open(S + a, encoding='utf-8').read()
    s = s.replace('tmp/x1205/', T)
    s = s.replace('night_word23', 'night_word24').replace('tmp/x1204/night_word22/', 'tmp/x1205/night_word23/')
    s = s.replace('fany_1205n', 'fany_1206n').replace("'--from', '2026-12-06'", "'--from', '2026-12-07'")
    for k in ('night_collect', 'night_onsale', 'night_fany', 'night_chain', 'night_more', 'ov_night', 'corich', 'pref'):
        s = s.replace(k + '05', k + '06')
    s = s.replace('night_1205', 'night_1206').replace('push_pm05', 'push_pm06').replace('overnight_1205', 'overnight_1206')
    s = s.replace('wait_noon05', 'wait_noon06').replace('night05p', 'night06p').replace("'night05'", "'night06'").replace('msg_night05p', 'msg_night06p')
    s = s.replace('fany_built53', 'fany_built63').replace('fany_inject_dry53', 'fany_inject_dry63').replace('fany_inject_apply53', 'fany_inject_apply63').replace('night_fany53', 'night_fany63')
    s = s.replace("'2026-12-05'", "'2026-12-06'").replace('12/5 ', '12/6 ').replace('（十三周目）', '（十四周目）')
    if a == 'night_1205.py':
        s = s.replace('_dt.datetime(2026, 12, 5, 22, 5)', '_dt.datetime(2026, 12, 6, 22, 5)')
        assert '2026, 12, 6, 22, 5' in s
    if a == 'push_pm05.py':
        s2 = re.sub(r"msg = \('12/6 夜の push.*?\\n\\n'", "msg = ('12/6 夜の push（今日2回目）＝昼の便（今日発売のぴあ 85件の締切・e+ heal_eplus_started・e+ の締切ずれ・隠れ枠ヒール・ぴあの見直し 組2と組0）・あべこうじの活動自粛のカード・抜き打ち30件・X 準備（12/7 の5本）・12/10 のまとめ動画の道具：prepush（畳み・会期・県・会場・欄・二重登録・今日発売の締切なし・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\\\\n\\\\n'", s, flags=re.S)
        assert s2 != s, 'push の文が替わらない'
        s = s2
    left = re.findall(r'x1205|12/5 |2026-12-05|night05|_1205|[a-z]05\.py', s)
    log.append('%s → %s 残り %r' % (a, b, left))
    io.open(T + b, 'w', encoding='utf-8').write(s)
io.open(T + 'mk_night06.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
