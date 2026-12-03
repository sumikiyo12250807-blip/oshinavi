# -*- coding: utf-8 -*-
# 12/7 発売のまとめの歌詞2本 → lyrics_matome_1207.html（tmp/x1202/vid/mk_lyrics_page1206.py と同じ写し方・注記だけ替える）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1120/x/mk_lyrics_page1124.py', encoding='utf-8').read()
s = s.replace("X = 'C:/Users/user/oshinavi/tmp/x1120/x/'", "X = 'C:/Users/user/oshinavi/tmp/x1203/vid/'")
s = s.replace("S = [('suno_classic_1124.txt', '① 11/24(火) 発売 クラシックとおでかけ'), ('suno_live_1124.txt', '② 11/24(火) 発売 ライブ（J-POP・ロック・アイドル）')]",
              "S = [('suno_owarai_1207.txt', '① 12/7(月) 発売 お笑いと落語'), ('suno_jpop_1207.txt', '② 12/7(月) 発売 J-POP')]")
a = s.index("note = ("); b = s.index("cards = []")
s = s[:a] + 'note = %r\n' % io.open('C:/Users/user/oshinavi/tmp/x1203/vid/note1207.txt', encoding='utf-8').read().strip() + s[b:]
s = s.replace('まとめの歌詞 11/24', 'まとめの歌詞 12/7').replace('まとめの歌詞（11/24 発売）', 'まとめの歌詞（12/7 発売）').replace("'lyrics_matome_1124.html'", "'lyrics_matome_1207.html'")
assert 'suno_owarai_1207' in s and 'lyrics_matome_1207.html' in s and 'suno_classic_1124' not in s
exec(compile(s, 'page1207', 'exec'))
print('ok')
