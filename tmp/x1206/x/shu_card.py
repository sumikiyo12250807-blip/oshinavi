# -*- coding: utf-8 -*-
# 主役のカード（id65049 月亭方正落語会）を index.html から抜き出して shu_1207.txt に
import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = [json.dumps(e, ensure_ascii=False, indent=1) for e in E if e.get('id') in (65049,)]
io.open('C:/Users/user/oshinavi/tmp/x1206/x/shu_1207.txt', 'w', encoding='utf-8').write('\n\n'.join(out))
print(len(out))
print(out[0][:1500] if out else '')
