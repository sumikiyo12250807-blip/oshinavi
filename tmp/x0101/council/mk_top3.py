# 送りがな付き（取り→と）からも読みを拾う・確かめを増やす（1回だけ回す）
import io
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '                    pair.append((w, y))' + nl; assert s.count(a) == 1
s = s.replace(a, a + '                elif len(w) == 2 and "ぁ" <= w[1] <= "ん" and y.endswith(f(w[1])) and 1 < len(y) <= 6:   # 取り→と・歌る→うた' + nl + '                    one[w[0]].add(y[:-1])' + nl)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
p = 'tmp/x0101/council/test_top.py'; s = io.open(p, encoding='utf-8').read(); a = "['さんゆうていうたるべえ',''],"; assert a in s
s = s.replace(a, "['さんゆうていうたるた','歌る多'],['きりたに','切'],['はちみつ','蜂蜜'],")
io.open(p, 'w', encoding='utf-8').write(s)
