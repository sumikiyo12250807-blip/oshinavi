# ファンクラブ先行の読み直し（12/22・係）

報告もファイルもすべて日本語で。下の公式ページを1本ずつ開き（4秒以上あける・urllib で読めなければ WebFetch か web-fetch の係）、
そのページに書いてある **ファンクラブ（会員）先行** の受付と、その受付の対象の公演を、書いてある通りに読み取ってください。推測しない（県がページに無ければ "記載なし"）。
一般発売・プレイガイド先行・モバイル会員だけの受付・当たった人だけの席の抽選は読まない。会員ページ（ログインが要る所）には入らない。

見るページ：
https://befirst.tokyo/tour/dometour2027/news/93/
https://avex.jp/pg/news/ （PG の「PG LIVE TOUR 2027 ～AFTER SCHOOL～」東京公演の受付のお知らせを一覧から探して開く）
https://7minofficial.net/2026/12/21/9138/
https://starto.jp/s/p/live/10642
https://kazuya-kamenashi.com/KJ2027_w01/
https://jinakanishi.com/news/detail/1099
https://niziu.com/s/n123/news/detail/12312
https://fruitszipper.asobisystem.com/news/detail/99831
https://reject.jp/2026/11/27/reject-fes-vol1-3d-live/
https://reject-fc.com/events/reject-fes-vol1
https://www.uverworld.jp/feature/ticket_live2704_fc
https://event.higedan.com/feature/dometour2027_2028-fcw

書くファイル：C:/Users/user/oshinavi/tmp/x1222/fc/verify_H.json ＝配列。1件の形：
{"artist": 出演者, "name": 公演名そのまま, "url": 見たURL, "shows": [{"date":"YYYY-MM-DD","time":"HH:MM か 記載なし","venue":会場名そのまま,"pref":県}], "windows": [{"fc": 受付名そのまま, "start":"YYYY-MM-DD HH:MM","end":"YYYY-MM-DD HH:MM","method":"抽選/先着/記載なし"}], "quote": 受付期間が書いてある原文（200字まで）, "note": 気づいたこと}
1つのページに受付がいくつもあり、受付ごとに対象の公演が違えば、別の件に分ける。時刻が書いていなければ "YYYY-MM-DD" だけ。R9年・2027年に注意。ページが開けない・受付期間が書いていないものも {"url":…, "note":"読めない／期間の記載なし"} で残す。
メールアドレスや個人の名前は書かない。Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。
最後の返事は「見たページ n・読み取った受付 n・読めなかったページ」だけ短く。
