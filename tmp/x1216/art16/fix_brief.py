# -*- coding: utf-8 -*-
# 12/16 頼み書き：3本の節を差し替え・見本を 12/15 の3本に
import io
D = 'C:/Users/user/oshinavi/tmp/x1216/art16/'
s = io.open(D + 'brief.md', encoding='utf-8').read()
a = s.index('## 3本'); b = s.index('## 決まり')
s = s[:a] + io.open(D + 'three.md', encoding='utf-8').read() + s[b:]
s = s.replace('# 12/15 記事3本', '# 12/16 記事3本')
s = s.replace('C:\\Users\\user\\oshinavi\\tmp\\x1212\\art12\\harada.md', 'C:\\Users\\user\\oshinavi\\tmp\\x1215\\art15\\orange.md')
s = s.replace('C:\\Users\\user\\oshinavi\\tmp\\x1212\\art12\\fuyumi.md', 'C:\\Users\\user\\oshinavi\\tmp\\x1215\\art15\\ulfuls.md')
s = s.replace('C:\\Users\\user\\oshinavi\\tmp\\x1209\\art09\\yomikyo.md', 'C:\\Users\\user\\oshinavi\\tmp\\x1215\\art15\\sanninbanashi.md')
assert 'x1215\\art15\\orange.md' in s and 'oshio.md' in s
io.open(D + 'brief.md', 'w', encoding='utf-8', newline='').write(s)
print('ok')
