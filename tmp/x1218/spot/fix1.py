# -*- coding: utf-8 -*-
# 12/18 抜き打ちの 🟠（出演者・公演名）を売り場の表記で直す（result_1.md・result_2.md）
import io, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
p = R + 'index.html'
text = io.open(p, encoding='utf-8', newline='').read()
s, end, E = C.locate(text)
by = {e['id']: e for e in E}
n = 0
def setart(i, old_sub, new):
    global n
    e = by[i]
    assert old_sub in (e.get('artist') or ''), (i, e.get('artist'))
    e['artist'] = new; n += 1
setart(55143, '日本バレエ協会', '渡久地円香／渡久地真理子／厚地康雄／中野吉章／安中勝勇')
setart(64893, '関西テレビ放送', '吉田仁人（M!LK）／紫吹淳／風間杜夫')
setart(55773, '名曲サロン', 'naco（司会）／中島結里愛／中谷哲太朗／矢澤遼')
setart(43411, 'ジョックロック', '矢野・兵動／ロザン／ミルクボーイ／金属バット／ネイビーズアフロ／桂あおば／桂三実／華山／ジョックロック／大王／清川雄司／生姜猫')
e = by[62106]
assert e['name'] == '映薫とやすえのラッハーンで脳みそチューチューしちゃうぞ'
e['name'] = '映薫とやすえのラッハーンで脳みそチューチューしちゃうぞ　みたいなディナーショー part10　～祝10回！気づけば80才！誰も止める人おらんかったんか～い！～'; n += 1
nl = '\r\n' if '\r\n' in text[:s] else '\n'
new = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
io.open(p, 'w', encoding='utf-8', newline='').write(new)
print('直した', n)
