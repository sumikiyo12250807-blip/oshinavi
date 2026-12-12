# -*- coding: utf-8 -*-
# 独立FC 🟡2 の直し：「今日は」を外す（その日にしか正しくない）／お笑いは歌詞に入れていない行もある＝「歌と字幕で紹介するわ」
import io
p = 'C:/Users/user/oshinavi/tmp/x1212/vid/sns_1216.txt'
s = io.open(p, encoding='utf-8').read()
for a, b in (('今日は70年代の夕暮れの路上で', '70年代の夕暮れの路上で'), ('今日は昭和の木造校舎の', '昭和の木造校舎の'),
             ('お笑いと落語のチケットを歌ったわ🎸', 'お笑いと落語のチケットを、歌と字幕で紹介するわ🎸')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
