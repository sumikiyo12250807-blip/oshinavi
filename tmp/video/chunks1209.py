# -*- coding: utf-8 -*-
# 12/9 まとめのカラオケの歌詞の塊（chunks1208.py の形）
#   時刻＝transcribe2（lyrics_times2.txt）の言葉の頭。字幕の文言はサイトの表記・「おしなび」は「推しNAVI」・検索の行は URL（小文字 oshinavi.jp）
#   p＝J-POP・アイドル・声優（おしなびどっと (8).mp3 87.0秒）／o＝お笑いと落語（おしなびどっと (9).mp3 63.6秒）
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
V = 'C:/Users/user/oshinavi/tmp/video/'
P = [
    [('12月9日の 発売の', [10.7, 13.2]), ('J-POPと アイドルと 声優の', [14.4, 16.6, 17.7]), ('チケット 言うわよ', [18.3, 18.9])],
    [('朝 9時', [20.0, 20.6]), ('森口博子 たち 愛知', [21.0, 23.0, 23.4])],
    [('朝 10時', [24.0, 24.5]), ('宇崎竜童 北海道', [25.6, 26.7]), ('小林千晃 たち 東京', [28.3, 29.5, 29.9])],
    [('午前 11時', [31.2, 32.0]), ('堀内孝雄 東京 先行', [33.1, 34.3, 35.1]), ('海援隊 東京 先行', [35.6, 36.7, 37.4])],
    [('お昼 12時', [38.1, 39.0]), ('辻本達規 たち 愛知', [40.4, 42.8, 43.8])],
    [('アニソンも フォークも', [45.4, 48.3]), ('そろってるのよ', [49.8])],
    [('公演と アーティストの', [52.1, 53.2]), ('紹介も 載せてるわね', [54.2, 55.3])],
    [('売り場まで', [56.9]), ('案内するのは 推しNAVI', [58.0, 60.1])],
    [('oshinavi.jpで', [61.4]), ('名前を 検索してね', [62.7, 63.8])],
    [('Xの フォローも', [66.2, 67.4]), ('しといてね', [68.7])],
    [('oshinavi.jp', [70.9]), ('なのよ', [74.4])],
]
O = [
    [('12月9日の 発売の', [3.8, 5.8]), ('お笑いと 落語の', [6.9, 7.8]), ('チケット 言うわね', [9.1, 10.2])],
    [('朝 10時', [11.6, 12.2]), ('フースーヤ 大阪', [12.7, 13.6])],
    [('天才ピアニスト たち 大阪', [14.4, 15.8, 16.1]), ('桂米團治 たち 大阪', [16.8, 18.1, 18.4])],
    [('立川志らく たち 広島 ほか', [19.1, 20.1, 20.5, 21.0]), ('立川談笑 東京', [21.8, 24.2])],
    [('午前 11時', [25.7, 26.1]), ('見取り図 長崎 先行', [27.5, 28.3, 29.0])],
    [('末成映薫 たち 大阪 先行', [31.0, 32.7, 33.7, 34.4])],
    [('漫才も 落語も', [35.7, 36.8]), ('まだまだ あるのよ', [37.8, 38.5])],
    [('公演と アーティストの', [39.3, 40.5]), ('紹介も 載せてるわ', [41.4, 42.7])],
    [('売り場まで', [45.1]), ('案内するのは 推しNAVI', [46.2, 47.4])],
    [('oshinavi.jpで', [49.6]), ('名前を 検索してね', [50.7, 51.5])],
    [('Xの フォローも', [54.3, 55.4]), ('忘れないでね', [56.2])],
    [('oshinavi.jp', [58.4]), ('なんだわ', [60.5])],
]
JOBS = {'p': ('matome1209p', P, 75.7, 87.0, 101.8), 'o': ('matome1209o', O, 61.3, 63.6, 104.0)}
from PIL import ImageFont, ImageDraw, Image
KF = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 66)
d = ImageDraw.Draw(Image.new('RGB', (1, 1)))
for key in (sys.argv[1:] or ['p', 'o']):
    name, CH, sung_end, dur, bpm = JOBS[key]
    o = io.open(V + 'chunks1209_%s.txt' % key, 'w', encoding='utf-8')
    bad, last = [], 0
    for c in CH:
        assert len(c) <= 4
        for row, tt in c:
            assert len(row.split(' ')) == len(tt), (row, tt)
            for t in tt:
                if t < last:
                    bad.append(('時刻が戻る', row, t))
                last = t
        assert 'おしなび' not in ''.join(r for r, _ in c)
    json.dump({'chunks': CH, 'sung_end': sung_end, 'dur': dur, 'bpm': bpm}, io.open(V + name + '/chunks_1209.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    o.write('=== %s 塊 %d・行 %d・時刻の戻り %s\n' % (name, len(CH), sum(len(c) for c in CH), bad or 'なし'))
    for c in CH:
        for r, _ in c:
            w = int(d.textlength(r, font=KF))
            o.write('%4d %s%s\n' % (w, r, '  ← 960px 超え' if w > 960 else ''))
    o.close()
    print(io.open(V + 'chunks1209_%s.txt' % key, encoding='utf-8').read())
