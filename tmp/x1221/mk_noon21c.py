# -*- coding: utf-8 -*-
# noon21.py の push より後（e+ 3分の1の照合 → 公演の抜け → ぴあの見直し）だけを切り出す＝メモリ不足で止められた続き
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1221/noon21.py', encoding='utf-8').read()
head = s[:s.index("W('開始')")]
tail = s[s.index('# 3) e+'):]
out = head + "W('続き（push のあと）開始')\nOK1 = [True]\n" + tail
io.open('C:/Users/user/oshinavi/tmp/x1221/noon21c.py', 'w', encoding='utf-8').write(out)
print(len(out))
