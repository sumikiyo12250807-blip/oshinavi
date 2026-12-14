# 12/18 まとめ動画2本の SNS の文と表紙の独立ファクトチェック

報告もすべて日本語で。

## 見るもの
- C:\Users\user\oshinavi\tmp\x1214\vid\sns_1218.txt（2本・TikTok 説明文／YouTube タイトル／Instagram）
- 表紙 C:\Users\user\Downloads\oshinavi_1218_owarai_thumb.jpg・oshinavi_1218_jpop_thumb.jpg（画像として見る：日付・曜日・件数・名前の札・見せ方の一言）

## 確かめ方（自分で取り直す）
- 動画：C:\Users\user\Downloads\oshinavi_1218_owarai_matome.mp4・oshinavi_1218_jpop_matome.mp4 の長さ（imageio_ffmpeg の ffmpeg -i で測る・秒は四捨五入でよい）
- 字幕に流した行：C:\Users\user\oshinavi\tmp\video\matome1218o\rows_pick.json・matome1218p\rows_pick.json。件数（お笑い15件・J-POP は「20件以上」＝投票ページ2行と同じ公演の別の部の行を数えても外しても20件以上か）・時刻の幅（最初と最後の発売時刻）・並べた名前が本当に字幕の行にあるか・「◯◯の先行」と書いた組が先行（pre が（先行））の行か・先行の件数
- 見せ方：
  - お笑い＝演歌・紙芝居12枚のお話：C:\Users\user\oshinavi\tmp\video\matome1218o\poses\s01.png〜s12.png を画像として見る（雪の夜に寄席へ・鶴を追いかけて月の寄席へ、と書いた）。C:\Users\user\oshinavi\plan.md の 14 行目
  - J-POP＝スウィングジャズ・昔のジャズクラブの舞台・ビッグバンドの姐さん5人：C:\Users\user\oshinavi\tmp\video\matome1218p\poses\j1.png〜j6.png・bgt.png・jazz_f030.png を画像として見る。曲の種類は plan.md の 14 行目
  - 絵や plan に無い見せ方を文に書いていたら🟠
- 曜日（datetime で 2026-12-18）・YouTube タイトルの字数（# まで入れて100字以内）と # が5つ・TikTok のタグ9つ
- 決まり：ローチケの名前・「ぶん」「の分」・件数を盛る言い方・入場や購入の条件・その日にしか正しくない文・人の名前を曲の「〜風」と書かない・投票ページの行（FIRST DREAM・衛星とカラテア）や撮影会を名前に並べていないか

## 出力
- C:\Users\user\oshinavi\tmp\x1214\vid\fc_sns1218.md に、本ごとに 🔴（事実の誤り）／🟠（裏の取れない事実・決まり違反）／🟡（言い回し）で「文 → 正しい内容 → 根拠（ファイルと行）」。文のファイルは直さない。
- 最後の返答は 🔴🟠🟡 の件数と 🔴🟠 の中身だけ短く。
- Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。長い処理は .py に書いて1回で実行。メールアドレスは書かない。
