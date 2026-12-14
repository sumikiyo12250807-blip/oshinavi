# -*- coding: utf-8 -*-
# 12/14 08:1x メモリ不足で止められた夜通しの段（ov_night13）を B.LEAGUE の番人から回し直す
# 集めと組み立ては 08:04 に済んでいる（b_bleague.json 690件）＝その2つは飛ばし、番人→下見→投入（鍵の中）→番人→commit
import io, sys
P = 'C:/Users/user/oshinavi/tmp/x1213/ov_night13.py'
s = io.open(P, encoding='utf-8').read()
old = "    rc, _ = run(h, 'h_%s.txt' % v)\n    built = D + 'b_%s.json' % v\n    rc, _ = run(b, 'b_%s.txt' % v)\n"
assert old in s, '形が違う'
s = s.replace(old, "    built = D + 'b_%s.json' % v\n    W(v + ' 集めと組み立ては済み（08:04）＝番人から')\n")
sys.argv = [P, 'bleague']
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
