# -*- coding: utf-8 -*-
# 12/13 の2本：5人がどの瞬間も隣と重ならないか・画面のふちで切れないか（0.1秒ごと）＝overlap1212.py の写し
#   python overlap1213.py o|p
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
KEY = sys.argv[1]
s = io.open('C:/Users/user/oshinavi/tmp/video/matome1211o/overlap_check.py', encoding='utf-8').read()
s = s.replace("sys.argv = ['render1211.py', 'o', 'none']", "sys.argv = ['render1213.py', '%s', 'none']" % KEY)
s = s.replace("tmp/video/render1211.py", "tmp/video/render1213.py").replace("stage_line(Image", "stage_dance(Image")
assert 'render1213' in s and 'stage_dance(Image' in s
exec(compile(s, 'overlap1213', 'exec'))
