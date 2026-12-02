# -*- coding: utf-8 -*-
# plan.md の 12/2 の最初の 🎬 の行の前に、抜き打ちの結果を1行足す
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
k = nl + '- 🎬'
i = s.find(k)
assert 0 < i < s.find('# ▶▶', 10)
add = (nl + '- ✅ 13:07 抜き打ち30件（seed 12022026・母数 16137）＝🔴2・🟠9：51991 岡山謎解き（日曜の回が「12/5公演」・会期1日＝tiget_harvest が帯だけに名前のある券種の日付を捨てていた→直して全件の番人を裏で）・27767 試作品vol2（TIGET 非公開→販売終了の印・heal_tiget が🔒にも印）・'
       '舟木一夫 長野 4/9 ほか e+ の受付4つ（gate_eplus_tour_shows が昼の道具の写しに入っていなかった→noon02.py に足した）・41517 和田唱 大阪・3699 NOISEMAKER 愛知（売り切れ）・出演者5枚・県2枚。'
       '台帳 tmp/x1202/spot/rootcause.md・commit（夜の push）▶ お疲れ様へ：和田唱 41517/32842・舟木一夫のツアー7枚を1枚にするか')
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
