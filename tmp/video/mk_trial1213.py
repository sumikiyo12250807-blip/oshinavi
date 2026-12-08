# -*- coding: utf-8 -*-
# 12/13 の試しページ（trial1213/）を作る＝試し動画2本＋止め絵
import io, os, shutil
V = 'C:/Users/user/oshinavi/tmp/video/'
T = V + 'trial1213/'
os.makedirs(T, exist_ok=True)
for k in ('o', 'p'):
    shutil.copy(V + 'matome1213%s/trial.mp4' % k, T + '%s_trial.mp4' % k)
    shutil.copy(V + 'matome1213%s/board.png' % k, T + '%s_board.png' % k)
html = '''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12/13 まとめ動画の試し</title>
<meta name="claude:search" content="12月13日発売のまとめ動画（お笑い・J-POP）の試し動画と止め絵の確認ページ。スカと男性ボーカルのディスコに合わせて姐さん5人が横一列で踊り、発売の行が早めの速さで下から流れる。">
<style>
/* VOICE やさしい確認票 / IDEA 舞台袖のモニター / PICTURE 試し動画そのもの / COLOUR 夜の紫と灯りの黄 / TYPE 丸ゴシック / LAYOUT 1本ずつ上から */
:root{color-scheme:light dark;--bg:light-dark(#fbf7ff,#17122a);--ink:light-dark(#22163a,#f3ecff);--sub:light-dark(#5b4a7a,#c9bde6)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Hiragino Maru Gothic ProN","M PLUS Rounded 1c",sans-serif}
.band{padding:clamp(18px,4vw,40px) max(4vw,14px)}
h1{font-size:clamp(24px,5vw,34px);line-height:1.2;margin:0 0 6px}
h2{font-size:21px;margin:0 0 4px}p{margin:4px 0 12px;color:var(--sub)}
video{display:block;width:min(100%,360px);border-radius:12px;background:#000}
.board{display:block;width:100%;max-width:960px;border-radius:10px;margin-top:12px}
ul{margin:6px 0 12px;padding-left:1.2em;color:var(--sub)}
</style></head><body>
<div class="band"><h1>12月13日発売のまとめ・試し動画</h1><p>音を出して見てね。下の横長の絵は、頭・途中・終わりの止め絵よ。流れる字幕は、12月12日より5割ほど速くしたわ。</p></div>
<div class="band"><h2>① お笑い・落語（スカ・約70秒）</h2>
<ul><li>背景：あたしが描いた海辺の野外ダンスホール（昼から夕方へ・虹色の光・ガーランドとスピーカー）</li>
<li>今回足した見せ方：ひざを上げるたびに頭の上に赤・黄・緑の音符がぴょこっと出る／サビで5色の紙吹雪</li>
<li>流れる字幕は8行を全部（1行約1.3秒）。行が少なくて曲が余るから、3周したあと4周目の途中で oshinavi.jp に着いて締めるわ</li></ul>
<video src="o_trial.mp4" controls playsinline preload="metadata"></video>
<img class="board" src="o_board.png" alt="お笑いの止め絵5枚"></div>
<div class="band"><h2>② J-POP・アイドル（男性の声のゆったりしたディスコ・約105秒）</h2>
<ul><li>背景：あたしが描いた夜のディスコ（回るミラーボール・金のすだれの舞台・揺れる色のスポット）</li>
<li>今回足した見せ方：指さすたびに指先で星がきらっと光る／サビで足もとに色の変わるスポットの光が広がる</li>
<li>流れる字幕は28行を全部（リクオ・プレゼンツの通し券は同じ催しだから1行に）。1周を流したあと、2周目の6行で oshinavi.jp に着いて締めるわ</li></ul>
<video src="p_trial.mp4" controls playsinline preload="metadata"></video>
<img class="board" src="p_board.png" alt="J-POPの止め絵5枚"></div>
</body></html>
'''
io.open(T + 'index.html', 'w', encoding='utf-8').write(html)
print('ok')
