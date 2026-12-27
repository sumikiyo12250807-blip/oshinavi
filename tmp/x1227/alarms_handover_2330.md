## cron: 43 23 27 12 *（1回きり）
【12/27 23:43 見回り】鍵 tmp/x1112/index.lock・未記録・目覚まし・夜通しの鎖が1本だけ動いているかを見る。push しない。

## cron: 7 1 28 12 *（1回きり）
【12/28 1:07 おっちゃんの抜き打ちを売り場で確かめて直す】tmp/x1227/night_chain27.txt で鎖が 0:30 に始まり tour_add27（e+）が終わって night_more27 に入ったのを見る（ぴあ・e+ を鎖が読んでいる間は同じ売り場を読まない）→ tmp/x1227/ochan/report_1227.md の A 優先（大西亜玖璃 61364・66950＋e+ の3公演／ミスイ 21358 の会場2つと 1/8 の別公演／65668 無銭・全グループ／70733 スタフラ／TAGRIGHT 5371 と 42999）→ B を売り場の生のページで裏を取り、合っていた分だけ直す → 番人 → commit（push しない）。そのあと 会場の欄4枚（51842・53766・57000・58961）・TIGET 未登録 548984・536699（ov_night27 が拾ったかも見る）。

## cron: 37 2 28 12 *（1回きり）
【12/28 2:37 夜通しの見回り】tmp/x1227/night_chain27.txt と night_more27.txt を見る＝止まっていないか・集めの段（night_more27）に入ったか・新着が何件増えたか（はじめの数は plan.md）・鍵 tmp/x1112/index.lock・メモリの空き。止められていたら memory feedback_bg_jobs_memory_limit の手順で1本ずつ回し直す。変わりがなければ plan.md に1行で終える。push しない。

## cron: 17 5 28 12 *（1回きり）
【12/28 5:17 夜通しの見回り】tmp/x1227/night_chain27.txt の段・新着とカードの数（朝の報告用に plan.md へ）・zero_night27.txt の 🚨・鍵・メモリを見る。朝の道具（tmp/x1226/mk_morning27.py の形で tmp/x1228 へ写す）を用意する＝rest27 は tmp/x1228/morning_go28.started と after_push28.done の印を待つ。push しない。

## cron: 23 5 28 12 *（1回きり）
【12/28 05:23 歌詞】memory feedback_suno_lyrics_rules・feedback_lyrics_copy_page_and_japanese_only を全文 Read → 1/1(金) 発売のまとめ2本（お笑い・J-POP）の歌詞を 6:30 までに作る → 登録の公演と突き合わせて食い違い0 → チャットに全文とジャンルの候補を同じ返事で出す → plan.md の「いまの歌詞」を差し替え → PushNotification。

## cron: 13 9 28 12 *（1回きり）
【12/28 09:13 Gemini の日替わり】gemini.google.com/scheduled の「日替わりチケット情報リサーチ」を Chrome で読み（月曜＝J-POP）、書いてあることを公式ページで確かめられた分だけ OSHINAVI に載せる（commit だけ・昼の push で公開）。取り扱わない売り場（ZAIKO・livePocket・ローチケ・SPWN・カンフェティ・Jリーグチケット・CN）はブラウザでも開かない・載せない。終わったら翌日 09:13 の分を CronCreate で入れ直す。

## cron: 47 11 28 12 *（1回きり）
【12/28 11:47 仙台89ERS】memory project_89ers_watch.md を全文 Read してから、公式のニュースのトピックスを見る（tmp/x1227/news89.py の形・https://www.89ers.jp/news/）。12/27 横浜BC 戦の結果も確かめる。今夜 19:00 発売（ホーム 3/6・3/7 茨城・3/17 滋賀）をすちこに声かけ・明日 12/29 19:00 発売（アウェー 佐賀 3/13・3/14）を売り場で確かめて知らせる（PushNotification も）。翌日 11:47 の分を入れ直す。
