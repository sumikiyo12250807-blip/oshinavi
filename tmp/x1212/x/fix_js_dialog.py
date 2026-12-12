# -*- coding: utf-8 -*-
# 予約の JS の本文欄を、投稿の窓（role=dialog）の中だけから探す形にする（家のタイムラインの欄と取り違えない・12/11 の直し）
import io, glob
A = "document.querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
B = "(document.querySelector('[role=\"dialog\"]')||document).querySelector('[data-testid=\"tweetTextarea_0\"][contenteditable=\"true\"]')"
for f in glob.glob('C:/Users/user/oshinavi/tmp/x1212/x/js_*.txt'):
    s = io.open(f, encoding='utf-8').read()
    n = s.count(A)
    assert n == 3, (f, n)
    io.open(f, 'w', encoding='utf-8').write(s.replace(A, B))
    print(f[-14:], n)
