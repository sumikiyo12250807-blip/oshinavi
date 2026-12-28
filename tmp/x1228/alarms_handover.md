## 8d9609b6 cron `43 23 28 12 *`（1回だけ）
【12/28 23:43 見回り】鍵 tmp/x1112/index.lock・未記録・目覚まし・夜通しの鎖が1本だけ動いているかを見る。push しない。

## 0fe3b12d cron `33 0 29 12 *`（1回だけ）
【12/29 0:33 夜通しの集めを起こす】12/28 21時台にメモリ不足で止められた夜通しの鎖（まだ1段も始まっていなかった）を起こす。① tmp/x1228/night_chain28.txt・index.lock・動いている python・メモリの空きを見る（もう動いていたら起こさない・2本重ねない）② 動いていなければ `python -X utf8 tmp/x1228/night_chain28.py` を裏で1本だけ起こす（済んだ段は .cdone で飛ばす）③ plan.md に起こした時刻を書く。push はしない。2:37 と 5:17 の見回りで、また止められていたら鍵を確かめて同じ道具を1本だけ起こし直す。

## 6989774e cron `37 2 29 12 *`（1回だけ）
【12/29 02:37 夜通しの見回り】tmp/x1228/night_chain28.txt を見る＝①止められていないか ②集めの段（night_more28 以降）に入ったか・新着が何件増えたか（はじめの数は plan.md）③tour_add28.txt と pair_check.txt の結果。集めが始まっていなければ、e+ を使わない集めの段をその場で回す（重い道具は同時2本まで・ぴあは同時に1本）。止められていたら memory feedback_bg_jobs_memory_limit の手順で鍵を確かめ、続きから1本で回し直す（.cdone のある段は飛ばされる）。push はしない。結果は plan.md に1行。

## 38b0bf6f cron `17 5 29 12 *`（1回だけ）
【12/29 05:17 夜通しの見回り】tmp/x1228/night_chain28.txt・rest28.txt・zero_night28.txt を見る＝止まっていないか・どの段まで行ったか・新着が何件増えたか・「commit しない」と出た段はその場で中を見て直す。pair_check.txt の「同じ」の組は枠を見比べて1枚に寄せる候補を数える（書く前に鍵 tmp/x1112/index.lock）。朝の便の道具（tmp/x1229）の用意があるかも見る。push はしない。結果は plan.md に1行。

## f001cf05 cron `23 5 29 12 *`（1回だけ）
【12/29 05:23 歌詞】memory feedback_suno_lyrics_rules・feedback_lyrics_copy_page_and_japanese_only を全文 Read → 2027/1/2(土) 発売のまとめ2本（お笑い・J-POP）の歌詞を 6:30 までに作る → 登録の公演と突き合わせて食い違い0 → チャットに全文とジャンルの候補を同じ返事で出す → plan.md の「いまの歌詞」を差し替え → PushNotification。

## 1fb729c9 cron `13 9 29 12 *`（1回だけ）
【12/29 09:13 Gemini の日替わり】gemini.google.com/scheduled の「日替わりチケット情報リサーチ」→「チャットに移動」を Chrome で読み（火曜＝アイドル）、書いてあることを公式ページで確かめられた分だけ OSHINAVI に載せる（commit だけ・昼の push で公開）。先に index.html を名前で探し、e+ は tmp/x1228/gem28_ep.py の形で宮城などを見る。取り扱わない売り場（ZAIKO・livePocket・ローチケ・SPWN・カンフェティ・Jリーグチケット・CN）はブラウザでも開かない・載せない。終わったら翌日 09:13 の分を CronCreate で入れ直す。

## ab9e6f5a cron `47 11 29 12 *`（1回だけ）
【12/29 11:47 仙台89ERS】memory project_89ers_watch.md を全文 Read してから、公式のニュースのトピックスを見る（curl で tmp/x1227/89news.html に取り直し → tmp/x1227/news89.py・https://www.89ers.jp/news/）。今夜 19:00 発売（アウェー 佐賀 3/13・3/14）を声かけ。次に知らせる日は 1/6（1/7 12:00 名古屋戦 3/10）。翌日 11:47 の分を入れ直す。

