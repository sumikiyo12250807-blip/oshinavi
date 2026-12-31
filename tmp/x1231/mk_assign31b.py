# -*- coding: utf-8 -*-
# assign31 から TicketDive だけの2回目を作る（札 genre_found.json を当てる・朝の振り分けの done を待つ・extra も写す）
import io
s = io.open('tmp/x1231/assign31.py', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) >= 1 and (n is None or s.count(a) == n), (a, s.count(a)); s = s.replace(a, b)
rep("_LK = 'tmp/x1112/index.lock'\n", "while not os.path.exists('tmp/x1231/nassign31/done'):\n    time.sleep(20)\ntime.sleep(30)\n_LK = 'tmp/x1112/index.lock'\n")
rep("D = 'tmp/x1231/nassign31/'", "D = 'tmp/x1231/nassign31b/'")
rep("            _hit.append(_x['id'])", "            _ex = (_F[str(_x['id'])].get('extra') or [])\n            if _ex: _x['_extraGenres'] = list(dict.fromkeys((_x.get('_extraGenres') or []) + _ex))\n            _hit.append(_x['id'])")
a = s.index("KEY = {"); b = s.index('\n', a); s = s[:a] + "KEY = {'ticketdive': 'ticketdive'}" + s[b:]
rep("## 12/31 朝 新着の振り分け", "## 12/31 朝の2回目（TicketDive・名前で調べた札）新着の振り分け")
rep("（commit だけ・夜の push に乗る）", "（commit だけ・昼の push に乗る）")
compile(s, 'b', 'exec'); io.open('tmp/x1231/assign31b.py', 'w', encoding='utf-8').write(s); print('ok')
