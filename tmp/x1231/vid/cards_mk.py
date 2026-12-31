# cards_raw.json → cards_p.json（枚ごとの [字, x, y, 大きさ, 傾き]）と prep0104.py の場面5の読み方を枚ごとに
import io, json, math
X = 'C:/Users/user/oshinavi/tmp/x1231/vid/'
R = [[r for r in f if r[3] < 78] for f in json.load(open(X + 'cards_raw.json'))]
assert [len(r) for r in R] == [7, 7, 7], [len(r) for r in R]
A = [-14, -13, -13, 0, 12, 13, 14]; R[2][0][:2] = [160, 350]; R[2][1][:2] = [306, 196]; R[2][2][:2] = [472, 303]; R[2][4][:2] = [764, 304]; R[2][5][:2] = [941, 197]
NAME = [[('武部聡志', 22)], [('河口恭吾', 22)], [('ØMI', 40)], [('Luce', 23), ('Twinkle Wink☆', 14)], [('Arakezuri', 19)], [('タイトル', 21), ('未定', 23)], [('アイマイ！', 20)]]
out = []
for f in R:
    o = []; f = [[r[0], r[1] + 9] for r in f]
    for r, a, n in zip(f, A, NAME):
        for j, (t, fs) in enumerate(n):
            d = 0 if len(n) == 1 else (-13 if j == 0 else 12); o.append([t, r[0] - d * math.sin(math.radians(a)), r[1] + d * math.cos(math.radians(a)), fs, a])
    out.append(o)
json.dump(out, open(X + 'cards_p.json', 'w', encoding='utf-8'), ensure_ascii=False)
p = X + 'prep0104.py'; t = io.open(p, encoding='utf-8', newline='').read(); a = "json.load(open(X + 'cards_p.json', encoding='utf-8')):"
if a in t: io.open(p, 'w', encoding='utf-8', newline='').write(t.replace(a, "json.load(open(X + 'cards_p.json', encoding='utf-8'))[i]:"))
print('ok')
