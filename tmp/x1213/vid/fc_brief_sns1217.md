# 12/17 まとめ動画2本の SNS の文の独立ファクトチェック

報告もすべて日本語で。

## 見るもの
- C:\Users\user\oshinavi\tmp\x1213\vid\sns_1217.txt（2本・TikTok 説明文／YouTube タイトル／Instagram）

## 確かめ方（自分で取り直す）
- 動画：C:\Users\user\Downloads\oshinavi_1217_owarai_matome.mp4・oshinavi_1217_jpop_matome.mp4 の長さ（imageio_ffmpeg の ffmpeg -i で測る・秒は四捨五入でよい）
- 字幕に流した行：C:\Users\user\oshinavi\tmp\video\matome1217o\rows_pick.json・matome1217p\rows_pick.json（"rows" の中身）。件数・時刻の幅（最初と最後の発売時刻）・並べた名前が本当に字幕の行にあるか・「◯◯の先行」と書いた組が先行（pre が（先行））の行か・先行の件数。カミサマパレードは同じ公演名で3行（発売時刻と公演日が違う）＝「18件」と数えてよいかも見る
- 見せ方：
  - お笑い＝劇画の10コマのお話（C:\Users\user\oshinavi\tmp\video\matome1217o\poses\s01.png〜s10.png を画像として見る）・デスメタル・最後は6人で指さし。render1217.py の「story」のコメント（1750行あたり）と C:\Users\user\oshinavi\plan.md の 10 行目
  - J-POP＝水彩の夢の姐さん（三日月・雲で眠る・シャボン玉・羽で飛ぶ）・サビで流れ星：C:\Users\user\oshinavi\tmp\video\matome1217p\poses\d1.png〜d15.png と grab2.png を画像として見る・render1217.py の dream のコメント（1533行あたり）
  - 絵や render に入っていない見せ方を文に書いていたら🟠
- 曜日（datetime で 2026-12-17）・YouTube タイトルの字数（# まで入れて100字以内）と # が5つ・TikTok のタグ9つ
- 決まり：ローチケの名前・「ぶん」「の分」・件数を盛る言い方・入場や購入の条件・その日にしか正しくない文・人の名前を曲の「〜風」と書かない・投票ページの行（FIRST DREAM・衛星とカラテア）を名前に並べていないか

## 出力
- C:\Users\user\oshinavi\tmp\x1213\vid\fc_sns1217.md に、本ごとに 🔴（事実の誤り）／🟠（裏の取れない事実・決まり違反）／🟡（言い回し）で「文 → 正しい内容 → 根拠（ファイルと行）」。文のファイルは直さない。
- 最後の返答は 🔴🟠🟡 の件数と 🔴🟠 の中身だけ短く。
- Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。長い処理は .py に書いて1回で実行。メールアドレスは書かない。
