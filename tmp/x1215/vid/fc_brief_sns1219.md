# 12/19 まとめ動画2本の SNS の文と表紙の独立ファクトチェック

報告もすべて日本語で。

## 見るもの
- C:\Users\user\oshinavi\tmp\x1215\vid\sns_1219.txt（2本・TikTok 説明文／YouTube タイトル／Instagram）
- 表紙 C:\Users\user\Downloads\oshinavi_1219_owarai_thumb.jpg・oshinavi_1219_jpop_thumb.jpg（画像として見る：日付・曜日・件数・名前の札・見せ方の一言）

## 確かめ方（自分で取り直す）
- 動画：C:\Users\user\Downloads\oshinavi_1219_owarai_matome.mp4・oshinavi_1219_jpop_matome.mp4 の長さ（imageio_ffmpeg の ffmpeg -i で測る・秒は四捨五入でよい）
- 字幕に流した行：C:\Users\user\oshinavi\tmp\video\matome1219o\rows_pick.json・matome1219p\rows_pick.json。件数（お笑い38件・J-POP「60件以上」＝同じ公演の別の時刻の行を1つに数えても60件以上か）・時刻の幅（最初と最後の発売時刻）・並べた名前が本当に字幕の行にあるか（「空気階段・オズワルド」「柳家喬太郎・林家彦いち」「スキマスイッチ・FUNKY MONKEY BΛBY’S」のように組で書いたものは同じ行にあるか）・「◯◯の先行」と書いた組が先行（pre が（先行））の行か・先行の件数（お笑い8件と書いた）・先行と書かなかった名前が先行だけの行でないか
- 見せ方：
  - お笑い＝ブルースロック・深夜ラジオの DJ の姐さんがギターに乗って月夜に飛び出し、ラジオを聞いてる三毛猫のお部屋まで行く、と書いた：C:\Users\user\oshinavi\tmp\video\matome1219o\poses\s01.png〜s12.png を画像として見る。曲の種類は C:\Users\user\oshinavi\tmp\x1215\vid\shots1219.md と tmp\video\matome1219o\render1219.txt・mine.txt
  - J-POP＝ディスコファンク・光るタイルのダンスフロアで、14人のディスコの姐さんが入れかわりで踊る、と書いた：C:\Users\user\oshinavi\tmp\video\matome1219p\poses\s01.png〜s14.png・bgt.png・floor_f040.png・peek_*.png を画像として見る。14枚が全部動画に使われているか（render1219.txt・chunks_1219.json などで）・別々の姐さんか
  - 絵や段取りに無い見せ方を文に書いていたら🟠
- 記事の1行：「春蝶・吉弥と一之輔 三人噺」「ORANGE RANGE」「ウルフルズ」の記事が OSHINAVI に載っているか（C:\Users\user\oshinavi の pickup の記事のファイル・git log で 12/15 の昼に公開と書いてある）
- 曜日（datetime で 2026-12-19）・YouTube タイトルの字数（# まで入れて100字以内）と # が5つ・TikTok のタグ数
- 決まり：ローチケの名前・「ぶん」「の分」・件数を盛る言い方・入場や購入の条件・その日にしか正しくない文・人の名前を曲の「〜風」と書かない・投票ページや撮影会の行を名前に並べていないか

## 出力
- C:\Users\user\oshinavi\tmp\x1215\vid\fc_sns1219.md に、本ごとに 🔴（事実の誤り）／🟠（裏の取れない事実・決まり違反）／🟡（言い回し）で「文 → 正しい内容 → 根拠（ファイルと行）」。文のファイルは直さない。
- 最後の返答は 🔴🟠🟡 の件数と 🔴🟠 の中身だけ短く。
- Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。長い処理は .py に書いて1回で実行。メールアドレスは書かない。
