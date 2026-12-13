# -*- coding: utf-8 -*-
import io, os
s = io.open('C:/Users/user/oshinavi/tmp/x1212/noon12.py', encoding='utf-8').read()
s = s.replace('x1212', 'x1213').replace('noon12', 'noon13').replace("'2026-12-12'", "'2026-12-13'")
s = s.replace('datetime.date(2026, 12, 12)', 'datetime.date(2026, 12, 13)').replace('12/12 ', '12/13 ')
s = s.replace('session_01FQDm48KJEd5Ez9uEb73YBD', 'session_01FQDm4BVUFMCvS2hNE4DiF4')
old = s[s.index("msg('msg_push_noon13.txt', "):]
old = old[:old.index('\n')]
s = s.replace(old, "msg('msg_push_noon13.txt', '12/13 昼の push（今日1回目）＝夜通しの新着（CoRich 5件・県の穴埋め）・朝の便・抜き打ち30件の直し（海宝直人の売り切れの印4枠・愛知の e+ 3枠・出演者とジャンル）・ラストダンスは私にの架空の枠を外した・今日発売の締切を公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')")
assert 'x1212' not in s and "'2026-12-12'" not in s
os.makedirs('C:/Users/user/oshinavi/tmp/x1213', exist_ok=True)
io.open('C:/Users/user/oshinavi/tmp/x1213/noon13.py', 'w', encoding='utf-8').write(s)
print('ok', s.count('noon13'))
