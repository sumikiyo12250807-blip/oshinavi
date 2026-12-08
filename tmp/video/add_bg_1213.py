# -*- coding: utf-8 -*-
# 背景の台帳 bg_used.md に 12/13 の2本を足す
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
s = io.open(V + 'bg_used.md', encoding='utf-8').read()
add = ('- 2026-12-09 🆕あたしが描いた「昼→夕方の海辺の野外ダンスホール」（tmp/video/matome1213o/ska.mp4・71秒を通しで・mk_ska.py＝虹色の光・雲・波・白と青灰の市松の床・赤黄緑のスピーカー・ガーランド＝床の線 y450）＝12/13 お笑い（スカ A ee9560fd・スカの姐さん5人×3コマ＝ひざ上げ→ひざを曲げる→反対のひざ・音符・サビで紙吹雪・stage1213 の stage_dance・字幕は早めに 80px/秒）\n'
       '- 2026-12-09 🆕あたしが描いた「夜のディスコ」（tmp/video/matome1213p/disco.mp4・105.8秒・mk_disco.py＝紫の壁・回るミラーボール・金のすだれの舞台・揺れる色のスポット・光の粒＝床の線 y450）＝12/13 J-POP・アイドル（男性の声のゆったりしたディスコ B 6314ae84・70年代ディスコの姐さん5人×3コマ＝右上を指す→左下→左上・指先に星・サビで足もとのスポット・字幕は早めに 85px/秒）\n')
if '12/13 お笑い（スカ' not in s:
    s = s.rstrip('\n') + '\n' + add
    io.open(V + 'bg_used.md', 'w', encoding='utf-8').write(s)
print('ok')
