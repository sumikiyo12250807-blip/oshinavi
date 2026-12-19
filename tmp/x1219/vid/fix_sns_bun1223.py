# -*- coding: utf-8 -*-
# sns_1223.txt の TikTok・YouTube の文「発売の分を」（ぶん＝言わない決まり）を、件数の名詞に直す
import io
p = 'C:/Users/user/oshinavi/tmp/x1219/vid/sns_1223.txt'
s = io.open(p, encoding='utf-8').read()
for a, b in (('お笑いのチケット、12月23日（水）に発売の分を歌にのせて', 'お笑いのチケット、12月23日（水）発売の7件を歌にのせて'),
             ('J-POP とアイドルのチケット、12月23日（水）に発売の分を歌にのせて', 'J-POP とアイドルのチケット、12月23日（水）発売の16件を歌にのせて')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
assert 'の分' not in s and 'ぶん' not in s
io.open(p, 'w', encoding='utf-8').write(s)
print('直した')
