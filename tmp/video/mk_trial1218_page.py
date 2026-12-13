# -*- coding: utf-8 -*-
# 12/18 の試しページ（trial1218/）＝試し動画＋止め絵。出来た分だけ載せる（mk_trial1216_page.py の写し）
import io, os, shutil, sys
V = 'C:/Users/user/oshinavi/tmp/video/'
T = V + 'trial1218/'
os.makedirs(T, exist_ok=True)
have = []
for k in (sys.argv[1] if len(sys.argv) > 1 else 'op'):
    if os.path.exists(V + 'matome1218%s/board.done' % k):
        shutil.copy(V + 'matome1218%s/trial.mp4' % k, T + '%s_trial.mp4' % k)
        shutil.copy(V + 'matome1218%s/board.png' % k, T + '%s_board.png' % k)
        have.append(k)
shutil.copy('C:/Users/user/oshinavi/tmp/x1214/vid/kami_contact.png', T + 'kami_all.png')
SEC = {
    'o': '''<div class="band"><h2>① お笑い・落語（演歌・約2分）</h2>
<ul><li>🆕 絵：チャッピーに<b>昭和の紙芝居の絵柄で12枚つづきの話</b>を描いてもらったの。雪の夜に姐さんが寄席に着く、楽屋で挨拶、高座でお辞儀、扇子でお蕎麦をすする小話、客席が大笑い、演歌をこぶしで熱唱、手拍子、帰り道、みんなで手を振る、という流れよ</li>
<li>🆕 見せ方：木の紙芝居の舞台の扉が開いて始まり、絵を<b>右へすーっと引き抜いて</b>次の絵が出てくるわ（本物の紙芝居の抜き方）。最後は扉が閉じるの</li>
<li>🆕 右には寄席の<b>めくり</b>（名前の紙）。歌っている落語家さんの名前の頭で紙が上へめくれて、縦書きの名前と県が出るわ</li>
<li>🆕 背景：あたしが描いた夜の寄席の中（提灯がゆれて雪がちらちら）</li>
<li>流れる字幕は今の画面の行を全部（15行）。速さはいつもの 85px/秒で、余る時間はもう一周</li></ul>
<video src="o_trial.mp4" controls playsinline preload="metadata"></video>
<img class="board" src="o_board.png" alt="お笑いの止め絵">
<p>紙芝居の12枚（左上から順に）</p><img class="board" src="kami_all.png" alt="紙芝居の12枚"></div>''',
    'p': '''<div class="band"><h2>② J-POP・アイドル（スウィングジャズ・約74秒）</h2>
<ul><li>🆕 始まりは<b>白黒の古い映画</b>。丸い窓が開いて始まって、フィルムの傷やちらつきが入るの。サビの頭で白く光って、<b>ぱっとカラー</b>になるわ</li>
<li>🆕 上の<b>電球の看板</b>に、歌っている名前が左の字から順に灯るの（沢田研二・氷川きよし…）。サビからは oshinavi.jp</li>
<li>姐さん：40年代のビッグバンドの5人（ボーカル・トランペット・サックス・トロンボーン・ウッドベース）を6コマ、拍で動かしたわ。サビは金の紙吹雪</li>
<li>🆕 背景：あたしが描いた1940年代のジャズクラブ（赤い幕・金の放射の飾り・電球が追いかけっこ）</li>
<li>流れる字幕は J-POP とアイドルの行を全部（28行）</li></ul>
<video src="p_trial.mp4" controls playsinline preload="metadata"></video>
<img class="board" src="p_board.png" alt="J-POPの止め絵"></div>''',
}
html = '''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>12/18 まとめ動画の試し</title>
<meta name="claude:search" content="12月18日発売のまとめ動画（お笑い＝紙芝居と寄席のめくり・J-POP＝白黒の古い映画からカラーのジャズクラブ）の試し動画と止め絵の確認ページ。">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff8f1,#1d1420);--ink:light-dark(#2a1a22,#f8ecf0);--sub:light-dark(#6a4a52,#d6bfc8)}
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
<div class="band"><h1>12月18日発売のまとめ・試し動画</h1><p>音を出して見てね。横長の絵は、頭・途中・終わりの止め絵よ。</p></div>
''' + '\n'.join(SEC[k] for k in have) + '\n</body></html>\n'
io.open(T + 'index.html', 'w', encoding='utf-8').write(html)
print('ok', have)
