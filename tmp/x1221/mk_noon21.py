# -*- coding: utf-8 -*-
# 12/21 昼の便＝noon20.py の写し（日付・置き場・署名・push の文）
#  🆕 今日発売のぴあに、記事・抜き打ちで見つけた受付の抜け（55306 沢田研二 広島のぴあ3次・51526 lynch. 東京のぴあ2次先行・34346 林部智史）も一緒に heal --ids
import io, re
s = io.open('C:/Users/user/oshinavi/tmp/x1220/noon20.py', encoding='utf-8').read()
s = s.replace('x1220', 'x1221').replace('noon20', 'noon21').replace('2026-12-20', '2026-12-21').replace('12/20', '12/21')
s = s.replace('datetime.date(2026, 12, 20)', 'datetime.date(2026, 12, 21)')
s = s.replace('session_01FQDm48ZDPwGw9zhhvp2J5q', 'session_01FQDm48iBQVMjMGHZ7aWJj4')
a = "pia = sorted(set(by.get('pia', [])))"
assert s.count(a) == 1
s = s.replace(a, "pia = sorted(set(by.get('pia', [])) | {55306, 51526, 34346})")
i = s.index("msg('msg_push_noon21.txt', '") + len("msg('msg_push_noon21.txt', '")
j = s.index("')", i)
s = s[:i] + ('12/21 昼の push（今日1回目）＝夜通しの集め（FANY 186件・ぴあ・e+ 出演者ページ）・今朝の削除 2158件（公演日が過ぎた）・振り分け 917件・e+ の締切・'
             'ファンクラブ先行の見回り（新しく5件・シド／スーパー登山部に枠）・抜き打ちの直し（出演者5件・ハルサイの売り切れ）・今日発売の締切・記事の受付の抜け（沢田研二 広島・lynch. 東京）を公開：'
             'prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）') + s[j:]
assert 'x1220' not in s and 'noon20' not in s and '12/20' not in s, [l for l in s.splitlines() if 'x1220' in l or '12/20' in l][:5]
io.open('C:/Users/user/oshinavi/tmp/x1221/noon21.py', 'w', encoding='utf-8').write(s)
print('ok', len(s))
