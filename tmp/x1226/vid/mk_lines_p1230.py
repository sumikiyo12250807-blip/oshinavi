# -*- coding: utf-8 -*-
# 12/30 J-POP（Suno 462194bd・88.3秒）＝歌の秒（lyrics-alignment）から行ごとの字幕の時間＋plan.md に今朝の決まりごと
import io, json, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
L = [(12.67, 20.70, '気がついたら私の影が 旅に出てたの'), (22.28, 31.03, '12月30日の発売の J-POPとロックとアイドルのチケット言うわね'),
     (33.30, 34.36, '朝10時'), (34.58, 38.05, 'NMB48 大阪'), (38.19, 39.42, 'お昼12時'), (39.42, 42.67, 'FEST VAINQUEUR 大阪ほか'),
     (43.62, 44.76, '夜8時'), (45.02, 46.80, 'INUWASI 東京'), (47.60, 48.97, '夜9時'), (48.97, 52.95, 'NOB FROM CURIO 大阪'),
     (53.30, 54.57, '夜9時半'), (54.60, 55.97, 'ツヅリカ 東京'), (55.97, 57.05, '夜10時'), (57.06, 58.53, 'CODE:XIII 東京'),
     (58.65, 63.23, '迎えに行ったら日焼けして 金色に光ってたわ'), (63.59, 68.53, '公演とアーティストの紹介も載せてるわ'),
     (72.10, 76.26, '売り場まで案内するのは 推しNAVI'), (76.34, 79.63, '推しNAVIで名前を検索してね'), (79.93, 83.59, 'oshinavi.jp よ')]
R = [dict(start=a, end=b, text=t) for a, b, t in L]
assert all(x['end'] - x['start'] >= 1 for x in R) and all(x['end'] <= y['start'] + 0.001 for x, y in zip(R, R[1:]))
ly = [l for l in io.open(D + 'suno_jpop_1230.txt', encoding='utf-8').read().splitlines() if l and not l.startswith('[')]
assert len(ly) == len(R), (len(ly), len(R))
src = io.open(D + 'lyrics1230.py', encoding='utf-8').read().split("'jpop': {")[1]
names = re.findall(r"@@(.+?)@@', '(.*?)', \w+, (\w+)\)", src)
cap = [r['text'] for r in R if any(r['text'].startswith(n + ' ') for n, _, _ in names)]
assert cap == ['%s %s%s' % (n, p, 'ほか' if h == 'True' else '') for n, p, h in names], (cap, names)
json.dump(R, io.open(D + 'lines_p1230.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('行', len(R), '組', len(cap))
s = io.open('plan.md', encoding='utf-8', newline='').read()
i = s.index('題名「影の冬休み（ゴスペル2）」')
nl = '\r\n' if '\r\n' in s else '\n'
s = s[:i] + '✅ 12/26 9時すぎ すちこ「1曲目だな・これダウンロードおっけだよ」＝462194bd に決まり・取りこみ済み（tmp/video/matome1230p/song.mp3・残り1回）・歌詞は12.7秒から＝頭を切るか考える・字幕の時間 lines_p1230.json／お笑い 948842c0 はダウンロードの OK 待ち・lines_o1230.json ▶ ' + s[i:]
a = '  - 12/26 09:13 Gemini の日替わり'
assert s.count(a) == 1
s = s.replace(a, '  - ✅ 済み 12/26 09:13 Gemini の日替わり（今日はアイドル・足した分なし＝もう載っているか今日で終わる公演）▶ 夜に聞く：①hololive 8th fes.／SUPER EXPO 2027 の会場券（公式 https://hololivesuperexpo.hololivepro.com/2027/ticket/ ・3次先行 1/7 12:00〜1/14 5:59・一般 2/6 12:00）は売り場がローチケだけ＝取り扱わない決まり・公式ページへの案内なら載せてよいか ②まりなす8周年 配信（Z-aN・〜2/14 16:00 https://www.zan-live.com/ja/live/detail/11077 ）＝Z-aN は新しい売り場・載せてよいか' + nl + a)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
