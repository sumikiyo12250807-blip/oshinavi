# -*- coding: utf-8 -*-
import io, json
J = json.load(io.open('C:/Users/user/oshinavi/tmp/x1203/fc/N.json', encoding='utf-8'))
o = io.open('C:/Users/user/oshinavi/tmp/x1203/fc/urls_N.txt', 'w', encoding='utf-8')
for t in J:
    o.write(t['url'] + '\n')
o.close()
print(len(J))
