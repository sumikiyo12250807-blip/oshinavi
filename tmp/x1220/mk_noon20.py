# -*- coding: utf-8 -*-
# 12/20 昼の便の道具を 12/19 の写しから作る（日付・置き場・push の文を今日に）
import io
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'tmp/x1219/noon19.py', encoding='utf-8').read()
s = s.replace('noon19', 'noon20').replace('x1219', 'x1220').replace('2026-12-19', '2026-12-20').replace('12/19', '12/20')
s = s.replace('datetime.date(2026, 12, 19)', 'datetime.date(2026, 12, 20)')
s = s.replace('session_01FQDm47zLxwg7tF8FsxDKq3', 'session_01FQDm48ZDPwGw9zhhvp2J5q')
old = s[s.index("msg('msg_push_noon20.txt', '"):]
old = old[:old.index("')") + 2]
new = ("msg('msg_push_noon20.txt', '12/20 昼の push（今日1回目）＝夜通しの集め（ぴあ発売前 95件・TIGET 82件・e+ 出演者ページ）・今朝の振り分け・すちこの返事の直し（神楽SCOPE を外した分）・"
       "予定数終了 110枠の印・記事の独立FC の直し（三山ひろし 広島）・抜き打ちの直し（sumika 北海道の先行・出演者8件）・今日発売の締切を公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')")
s = s.replace(old, new)
io.open(R + 'tmp/x1220/noon20.py', 'w', encoding='utf-8').write(s)
print('ok', 'noon19' in s, s.count('x1220'))
