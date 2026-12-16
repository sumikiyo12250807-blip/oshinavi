# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/tmp/x1216/art16/fc_brief.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('# 12/15 記事3本', '# 12/16 記事3本')
a = s.index('- C:\\Users\\user\\oshinavi\\tmp\\x1216\\art16\\orange.md')
b = s.index('## やり方')
new = ('- C:\\Users\\user\\oshinavi\\tmp\\x1216\\art16\\oshio.md（押尾コータロー 25th Anniversary Live Tour「LOVE is All Around」・12/19 10:00 北海道の先行・R9年 1/16 10:00 一般発売）\n'
       '- C:\\Users\\user\\oshinavi\\tmp\\x1216\\art16\\fuufu.md（大地真央・中村梅雀『夫婦漫才』・12/18 10:00 ファミリーマートの先行（山形・宮城）・その後の一般発売）\n'
       '- C:\\Users\\user\\oshinavi\\tmp\\x1216\\art16\\tgk.md（吉本「東京グランド花月」R9年 2/16〜2/21 IMM THEATER・12/19 10:00 一般発売）\n\n')
s = s[:a] + new + s[b:]
s = s.replace('12/19 に一般発売になる会場の数え漏れや入れ違い', '今回の発売（12/18・12/19）とその後の一般発売の会場の数え漏れや入れ違い・日ごとの出演者')
s = s.replace('art15 の中だけ', 'art16 の中だけ')
assert 'oshio.md' in s and 'orange' not in s
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
