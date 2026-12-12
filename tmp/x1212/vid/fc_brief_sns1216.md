# 12/16 まとめ動画2本の SNS の文の独立ファクトチェック

報告もすべて日本語で。

## 見るもの
- C:\Users\user\oshinavi\tmp\x1212\vid\sns_1216.txt（2本・TikTok 説明文／YouTube タイトル／Instagram）

## 確かめ方（自分で取り直す）
- 動画：C:\Users\user\Downloads\oshinavi_1216_owarai_matome.mp4・oshinavi_1216_jpop_matome.mp4 の長さ（imageio_ffmpeg の ffmpeg -i で測る・秒は四捨五入でよい）
- 字幕に流した行：C:\Users\user\oshinavi\tmp\video\matome1216o\rows_pick.json・matome1216p\rows_pick.json（"rows" の中身）。件数・時刻の幅（最初と最後の発売時刻）・並べた名前が本当に字幕の行にあるか・「◯◯の先行」と書いた組が先行（pre が（先行））の行か・先行の件数
- 見せ方（70年代の夕暮れの路上・ヒッピーの服・ギター・窓に映る・まん中の子が立って歌う・5人／昭和の木造校舎の朝礼台・セーラー服・6人・アクロバット・組体操のピラミッド・曲の種類）：C:\Users\user\oshinavi\tmp\video\render1216.py（先頭の CFG とコメント・people の人数・window・pyr）と C:\Users\user\oshinavi\plan.md の 46 行目（すちこの注文と作った内容）。render1216.py に入っていない見せ方を文に書いていたら🟠
- 曜日（datetime で 2026-12-16）・YouTube タイトルの字数（# まで入れて100字以内）と # が5つ・TikTok のタグ9つ（J-POP は8つでよい）
- 決まり：ローチケの名前・「ぶん」「の分」・件数を盛る言い方・入場や購入の条件・その日にしか正しくない文・人の名前を曲の「〜風」と書かない

## 出力
- C:\Users\user\oshinavi\tmp\x1212\vid\fc_sns1216.md に、本ごとに 🔴（事実の誤り）／🟠（裏の取れない事実・決まり違反）／🟡（言い回し）で「文 → 正しい内容 → 根拠（ファイルと行）」。文のファイルは直さない。
- 最後の返答は 🔴🟠🟡 の件数と 🔴🟠 の中身だけ短く。
- Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。長い処理は .py に書いて1回で実行。メールアドレスは書かない。
