# -*- coding: utf-8 -*-
# 12/19 昼の便の道具を noon18.py から写す
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1218/noon18.py', encoding='utf-8').read()
old_push = s[s.index("msg('msg_push_noon18.txt', '"):]
old_push = old_push[:old_push.index("')\n") + 3]
new_push = ("msg('msg_push_noon18.txt', '12/19 昼の push（今日1回目）＝今朝の集め（チケットペイ・TIGET・ぴあの発売中/受付中）・宿のボタンに会場名と日付・記事3本（LINDBERG・グレン・ミラー・サンパチライブ）と記事のFCで見つかった登録の直し・抜き打ちの直し・今日発売の締切を公開："
            "prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')\n")
s = s.replace(old_push, new_push)
for a, b in (('x1218', 'x1219'), ('2026-12-18', '2026-12-19'), ('noon18', 'noon19'), ('12/18', '12/19'),
             ('datetime.date(2026, 12, 18)', 'datetime.date(2026, 12, 19)'),
             ('session_01FQDm49eKknHJVHZ1UVTePV', 'session_01FQDm47zLxwg7tF8FsxDKq3')):
    s = s.replace(a, b)
assert 'noon18' not in s and 'x1218' not in s
io.open('tmp/x1219/noon19.py', 'w', encoding='utf-8').write(s)
print('ok')
