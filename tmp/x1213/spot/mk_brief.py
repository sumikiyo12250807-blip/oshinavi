# -*- coding: utf-8 -*-
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1212/spot/brief.md', encoding='utf-8').read()
s = s.replace('x1212', 'x1213').replace('12/12 抜き打ち', '12/13 抜き打ち')
io.open('C:/Users/user/oshinavi/tmp/x1213/spot/brief.md', 'w', encoding='utf-8').write(s)
print(s.count('x1213'))
