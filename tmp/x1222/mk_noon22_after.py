# -*- coding: utf-8 -*-
# 12/22 昼の便が push のあとメモリ不足で止められた → noon22.py の「3) e+ 3分の1の照合」から後ろだけを noon22_after.py に写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1222/noon22.py', encoding='utf-8').read()
a = s.index('# 今日の昼の発売は')
b = s.index('# 3) e+ 3分の1の照合')
head = s[:a]
body = "W('（止められたあとの続き）e+ の照合から')\nOK1, OK2 = [True], [True]\n" + s[b:]
io.open('C:/Users/user/oshinavi/tmp/x1222/noon22_after.py', 'w', encoding='utf-8').write(head + body)
print('ok')
