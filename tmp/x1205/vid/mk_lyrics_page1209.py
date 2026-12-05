# -*- coding: utf-8 -*-
# 12/9 発売のまとめの歌詞2本 → lyrics_matome_1209.html（tmp/x1204/vid/mk_lyrics_page1208.py と同じ写し方）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1120/x/mk_lyrics_page1124.py', encoding='utf-8').read()
s = s.replace("X = 'C:/Users/user/oshinavi/tmp/x1120/x/'", "X = 'C:/Users/user/oshinavi/tmp/x1205/vid/'")
s = s.replace("S = [('suno_classic_1124.txt', '① 11/24(火) 発売 クラシックとおでかけ'), ('suno_live_1124.txt', '② 11/24(火) 発売 ライブ（J-POP・ロック・アイドル）')]",
              "S = [('suno_owarai_1209j.txt', '① 12/9(水) 発売 お笑いと落語'), ('suno_jpop_1209j.txt', '② 12/9(水) 発売 J-POP とアイドルと声優')]")
a = s.index("note = ("); b = s.index("cards = []")
s = s[:a] + 'note = %r\n' % io.open('C:/Users/user/oshinavi/tmp/x1205/vid/note1209.txt', encoding='utf-8').read().strip() + s[b:]
s = s.replace('まとめの歌詞 11/24', 'まとめの歌詞 12/9').replace('まとめの歌詞（11/24 発売）', 'まとめの歌詞（12/9 発売）').replace("'lyrics_matome_1124.html'", "'lyrics_matome_1209.html'")
assert 'suno_owarai_1209j' in s and 'lyrics_matome_1209.html' in s and 'suno_classic_1124' not in s
exec(compile(s, 'page1209', 'exec'))
print('ok')
