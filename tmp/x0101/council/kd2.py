import re, json, io, sys
sys.stdout.reconfigure(encoding='utf-8')
t = io.open('js/find.js', encoding='utf-8').read(); KY = json.JSONDecoder().raw_decode(t[t.index('{var KY=') + 8:])[0]
for c in '見取図春風亭桂': print(c, KY.get(c))
print('字の数', len(KY))
import pykakasi.kanji as K
T = K.Kanwa()._jisyo_table
for c in '見取図': print(c, {w: y for w, y in T[ord(c)].items() if len(w) == 1}, [w for w in T[ord(c)] if len(w) == 2][:12])
print([(e[:80]) for e in re.findall(r'"artist": ?"([^"]*見取り図[^"]*)"', io.open('index.html', encoding='utf-8').read())][:6], [e for e in re.findall(r'"artist": ?"(見取り図[^"]*)"', io.open('index.html', encoding='utf-8').read())][:3])
