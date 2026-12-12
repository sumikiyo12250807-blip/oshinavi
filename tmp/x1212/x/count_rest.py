# -*- coding: utf-8 -*-
# 予告ブロック（12/14・12/15）の「他にも◯件」を機械で数える＝素材の行数をジャンルの組ごとに足して、載せた5行を引く（x1125 の形）
import io, re
X = 'C:/Users/user/oshinavi/tmp/x1212/x/'
s = io.open(X + 'material_1213.md', encoding='utf-8').read()
s = s[s.index('# 2〜3日後の発売'):]
# 11/29 投稿の組（①スポーツ・おでかけ・舞台 ②お笑い ③音楽）に合わせた
G = {'mat01': {'sports', 'aisatsu', 'fanevent', 'other', 'art', 'kids', 'talkshow', 'hanabi', 'event', 'gourmet', 'circus', 'magic', 'gakusai',
               'engeki', 'musical', 'dento', 'dance', '2.5ji', 'movie', 'dinnershow', 'takarazuka', 'kaidan'},
     'mat02': {'owarai'},
     'mat03': {'enka', 'classic', 'jazz', 'chanson', 'musicetc', 'hougaku',
               'jpop', 'rock', 'idol', 'anime', 'utaite', 'yougaku', 'kpop', 'hiphop', 'vtuber', 'youtuber', 'seiyuu', 'fes', 'club', 'douyou'}}
def rough(n):
    if n <= 0: return 'なし'
    if n < 5: return '数件'
    if n < 10: return '10件近く'
    b = (n // 10) * 10
    return '%d件以上' % b if n - b <= 4 else '%d件近く' % (b + 10)
out = io.open(X + 'count_rest.txt', 'w', encoding='utf-8')
seen = set()
for day in ('2026-12-14', '2026-12-15'):
    part = s[s.index('## ' + day):]
    nxt = part.find('\n## ', 5)
    part = part if nxt < 0 else part[:nxt]
    cnt = {}
    for m in re.finditer(r'### (\S+)（行(\d+)', part):
        cnt[m.group(1)] = int(m.group(2))
    for k, gs in G.items():
        n = sum(v for g, v in cnt.items() if g in gs)
        out.write('%s %s 行%d → 5行載せて残り%d＝%s\n' % (day, k, n, n - 5, rough(n - 5)))
    seen |= set(cnt)
out.write('組に入っていないジャンル: %s\n' % sorted(seen - set().union(*G.values())))
out.close()
print(io.open(X + 'count_rest.txt', encoding='utf-8').read())
