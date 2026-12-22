# -*- coding: utf-8 -*-
# 12/22 昼の便の道具を 12/21 の noon21.py から写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1221/noon21.py', encoding='utf-8').read()
s = s.replace("D = 'tmp/x1221/'", "D = 'tmp/x1222/'").replace("T = '2026-12-21'", "T = '2026-12-22'")
s = s.replace('datetime.date(2026, 12, 21)', 'datetime.date(2026, 12, 22)')
s = s.replace('noon21', 'noon22').replace('12/21 昼', '12/22 昼')
s = s.replace('pia = sorted(set(by.get(\'pia\', [])) | {55306, 51526, 34346})', 'pia = sorted(set(by.get(\'pia\', [])))')
a = s.index("msg('msg_push_noon22.txt', ")
b = s.index('\n', a)
s = s[:a] + "msg('msg_push_noon22.txt', '12/22 昼の push（今日1回目）＝夜通しの集め（TicketDive 308件・FANY・e+ 出演者ページ）・今朝の削除・振り分け 361件・e+ の締切・記事3本（寺中友将・漫才のDENDO・MORISAKI WIN CLASSICS）と記事の登録の直し（DENDO に e+・森崎ウィン大阪の締切）・抜き打ちの直し（9mm 栃木の売り切れ・出演者6件・県）・名前の二重16件・今日発売の締切を公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')" + s[b:]
s = s.replace('session_01FQDm48iBQVMjMGHZ7aWJj4', 'session_01FQDm48AGG9mtoS4tsThhw1')
assert 'x1221' not in s and '2026-12-21' not in s and '55306' not in s and 'noon21' not in s
io.open('C:/Users/user/oshinavi/tmp/x1222/noon22.py', 'w', encoding='utf-8').write(s)
print('ok')
