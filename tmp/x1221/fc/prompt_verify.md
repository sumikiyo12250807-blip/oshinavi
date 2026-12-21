# ファンクラブ先行の読み直し（12/21・係）

報告もファイルもすべて日本語で。下の公式ページを1本ずつ開き（4秒以上あける・urllib で読めなければ WebFetch か Claude in Chrome の新しいタブ。終わったらタブを閉じる・クッキーは断る）、
そのページに書いてある **ファンクラブ（会員）先行** の受付と、その受付の対象の公演を、書いてある通りに読み取ってください。推測しない（県がページに無ければ "記載なし"）。
一般発売・プレイガイド先行・モバイル会員だけの受付・当たった人だけの席の抽選は読まない。

見るページ：
https://breakerz-web.net/special/20th/live-2027-vs-/
https://www.upfc.jp/helloproject/news_detail.php?@uid=rjXYhazMiXXqvRAL
https://orangerange.com/news/detail/5706
https://www.uverworld.jp/news/detail/3261
https://member.vaundy.jp/feature/ARENATOUR_2728?lang=ja
https://sid-web.info/news/359644
https://superclimbingclub.com/schedules/133404

書くファイル：C:/Users/user/oshinavi/tmp/x1221/fc/verify_F.json ＝配列。1件の形：
{"url": 見たURL, "fc": 受付名そのまま, "shows": [{"date":"YYYY-MM-DD","venue":会場名そのまま,"pref":県}], "windows": [{"start":"YYYY-MM-DD HH:MM","end":"YYYY-MM-DD HH:MM"}], "quote": 受付期間が書いてある原文（200字まで）}
1つのページに受付がいくつもあり、受付ごとに対象の公演が違えば、別の件に分ける。時刻が書いていなければ "YYYY-MM-DD" だけ。R9年・2027年に注意。
メールアドレスや個人の名前は書かない。Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。
最後の返事は「見たページ n・読み取った受付 n」だけ短く。
