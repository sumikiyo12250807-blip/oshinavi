# 🧭 OSHINAVI 行動プレイブック（何かする前に必ずこの表で該当行を見る→挙げたmemoryを全文Read→動く）

**使い方**：作業を始める前に「これは何の行動か」を決め、下表の該当行を見る。「読む」欄のmemoryファイルを**全文Read**（一行要約で動かない）。「罠」は即席チェック。迷ったら止まって聞く。

---

## 🚨ゲート（2026-08-16 全面変更＝**ユーザーのGO待ちは無くなり「エージェント検証」に置き換わった**）
push・削除・振り分け、**3つとも自走してよい**。ただし**必ず次のA/B/Cを守る**（出典：feedback_selfrun_gates_only_two / feedback_push / feedback_user_confirms_expired / feedback_new_pool_ok_before_assign を全文Read）。

| | 必須 |
|---|---|
| **A 検証** | **別エージェントに独立再導出させて疑義ゼロ**（あたしの結論を見せない）＋機械ゲート全通し（check_badges／reconcile_pia --ids／check_order.js／CRLF指紋） |
| **B 保留**<br>🚨**止まるのは禁止** | **疑義・迷い・相談が1つでもあれば「その件だけ保留」**にして①質問を出す②**すぐ別の作業へ移る**③**返事が来るまで聞き続ける**。<br>🚨**便や作業を止めない・自分で決めない**（2026-08-26「止まるのはダメよ／プッシュも、迷ったのは省いておいてプッシュしとくの」）。<br>特に**振り分けのジャンル判断**と**削除の除外条件**（売り切れ／発売時刻前／w.pia直販0券種／他社に生き枠／抽選結果待ち／ぴあだけの照合） |
| **C 残す** | **後から見られるリンク**＝削除は公演名＋確認用直URL、振り分けは公演名＋ジャンル＋URL。**報告に出す＋`logs/` にも残す**（携帯から遡れるように） |
| **🆕振り分け（2026-10-20〜）** | 🚨🚨**新着の全部（ぴあ以外も）を、毎日ゲートを通してからあたしが振り分ける**（すちこ「毎日振り分けも任せるわ　今日から、新着の全部、ゲート通してから振り分けをしていって」）。ゲート＝売り場ごとの番人を振り分ける直前に（TIGET／ZAIKO／FANY／livePocket indep／e+ reconcile_eplus FAIL0／楽天 reconcile_rakuten）＋gate_fields。通らない・ジャンルの札が無い・迷う分はプールに残して件数を報告。**下の⛔例外の「振り分けはユーザーの確認後」は失効**。[[feedback_nonpia_user_eyes_until_gate]] 10/20項 |
| **⛔例外（10/20に振り分けの部分だけ失効）** | 🚨🚨**ぴあ以外（e+／楽天／ローチケ）で載せるイベントは、ユーザーが「目視で」確認する。ただし確認の場は OSHINAVI の「✨新着」タブ＝🚨🚨確認用の表・ページを作らない**（2026-09-05 ユーザー明示「**表はいらない／普通に新着に載せてもらっていい／後で確認する**」。2026-09-01 の[[feedback_check_on_oshinavi_not_tables]]と同じ内容を再確認）。<br>**やること**＝機械ゲート（`gate_eplus_slots.py`／`reconcile_eplus.py`／`check_badges`／`check_order`／CRLF指紋）を全部通す → `genre:"new"` で**投入する** → 「新着に◯件入れたわ」と1行だけ報告。<br>🚨**振り分け（新着タブから出すこと）だけがユーザーの確認後**。投入は止めない。<br>⛔失効＝「載せる中身を表で見せてOKをもらってから投入」（2026-08-27の形）。表は**あたしが作った写し**で、ユーザーが見たい実物ではない。<br>Why＝`reconcile_eplus.py` はぴあほど事故を積んでいない＝まだ鉄壁でないので、最後の1枚は人の目で埋める。自走に移す時期は**ユーザーが決める**。<br>[[feedback_nonpia_user_eyes_until_gate]]／[[feedback_check_on_oshinavi_not_tables]]／ぴあ由来は従来どおり自走OK |

🚨**毎朝 `node tools/check_zero_badge.js` を回す**（2026-08-20新設）＝「カードは出るのに買える枠が0」を拾う唯一の網。🆕🚨12/27〜 数えて終わりにせず `tools/zero_refill.py --third` で取り直して入れる（夜の鎖の zero_night の段・朝は残った 🚨 を見る）。
終了コード2が出たら放置しない（2026-08-20に54件が埋もれていた）。

**push**＝🆕12/11〜**1日2回＝昼 13:30〜14:00（本日発売の締切を入れてから）と夜 19:45（20:01 の X 投稿の前）**・朝の便と 22:07 の夜の便は commit だけ（[[feedback_push]] 12/11項）・**push後は何を上げたか1行報告**。
🚨**迷った件はpushから省いて、残りは押す**＝返事待ちで便ごと止めない（2026-08-26）。
🚨**便の中でpushはいちばん最後**＝**中身を直し切ってから公開する**（[[feedback_push]] の2026-08-26項）。
　**朝**＝振り分け・新着収集まで／**昼**＝本日発売の締切を差し替えてから／**夜**＝X投稿の公演の取りこぼしを潰してから。
　ルーチンの前に押すと「買えない枠を消した結果」が昼まで出ない＝**買えないものを半日載せたままになる**。クレジットの話ではない。
🚨**便を締める前に3点を機械で確認する**（2026-08-18に未pushのまま「今日は終わり」と報告した）＝
①`git log --oneline origin/main..HEAD` が空か ②EVENTSを触ったら `build_ai_page.py` を回したか
③push直前に `reconcile_pia.py --new` を通したか。**自分の過去の発言を写して報告しない**（[[feedback_unpushed_commit_check]]）。
⚠️**「自走OK」は「検証を飛ばしてよい」ではない**。緩む局面で緩い方に転んだ事故が3回ある（7/19・7/31ほか）。**迷ったら消さない・押し切らない**。

---

## 🕐 1日の運転（2026-08-16 ユーザーと合意）

**ユーザーの「おはよう」で開始 → 朝／昼／夕方／夜の4便**。完全自動ではなく「**止まってよい自走**」＝
ゲートで止まって携帯から返事をもらい、その場から再開する。手順書は **`.claude/skills/day/SKILL.md`**（`/day`）。

| 便 | やること | 止まる所 |
|---|---|---|
| 🌅朝 | 🚨**①朝のルーチン（期限切れtriage→隠れ枠ヒール→「〆切日に発売時刻」型の掃除→削除→check_zero_badge）②前夜の新着をチェック ③振り分け ④新着を収集 ⑤最後にpush**（🚨**2026-08-26夜ユーザー修正＝pushは朝の便のいちばん最後**。「前日と変わりないのにプッシュしてどうすんのよ」）<br>🚨🚨**④は「発売前を1周」で終わらせない＝受付中(rlsStatus=0101)も回す**（2026-09-07 ユーザー決定「締切4日先の縛りは外していいわ　明日から受付中も回して」）。**締切が近くても載せる**。ぴあ在庫11,547件に対し登録は約55%＝残り5,200件の大半が「発売中」 | 相談があれば止まる（8/16以降GO待ち無し） |
| ☀️昼 | 隠れ枠ヒールをもう一度。🚨**普通は12時以降**・その日に**14:00発売の枠があるなら14時より後**にずらす（発売時刻の後でないとぴあが締切を出さない） | 同上 |
| 🌆夕方 | （新着収集は**朝に前倒し**した＝2026-08-16変更） | — |
| 🌙夜 | 🚨**着手は17:00**（20:01予約に間に合わせるため）。X投稿＝**Xフォロワー多い順トップ4＋まとめ1本**（🚨2026-08-17＝**選定でユーザーに聞かない・着手はもっと早く**）。本文はFable。予約は**20:01から15分おき**（`:01/:16/:31/:46`）＝🚨2026-08-30に19:01から変更（実測でクリック率は夜20-23時0.45%／夕17-19時0.27%）。<br>🚨**予約したら、投稿に出した公演のチケット取りこぼしをぴあで総ざらいして潰す→直してからpush**（2026-08-26） | **文面はユーザーが見てから予約**（ここは従来どおり） |

🚨**新着50件は「投入した翌日」に再チェックを通してからpush**（ユーザー明示）。詳細 `project_daily_operation`

---

## 行動別チェックリスト

| 行動 | ゲート | 動く前に全文Readするmemory | 🚨罠（これで事故った） |
|---|---|---|---|
| **朝ルーチン** | 自走 | **feedback_selfrun_gates_only_two** / **feedback_push** / feedback_morning_routine / feedback_plan_md / **feedback_zero_badge_gate** | ①plan.md②check_expired③ヒール④昼もう一度ヒール。🚨🆕**2026-09-23＝隠れ枠（本日発売で締切が入っていない枠）は売り場ごとにヒールを回さないと減らない**。`heal_stale_deadlines` は**ぴあしか見ない**＝夜の実測で114枠のうち ぴあは3枠だけ、TIGET85・FANY24だった。**heal_tiget / heal_fany（--src必須）/ heal_zaiko も回す**。🚨**振り分け/削除/pushは承認不要（上のゲートA/B/C）**＝検証が通ったらその場でやって「やった」と報告。「〜したら押すわね」「〜の順に進めるわね」でターンを閉じない（2026-09-16・09-17 に叱られた＝番人 `.claude/hooks/no_plan_close_guard.py`） |
| **期限切れ削除** | 自走（A/B/C必須） | 🚨🚨**まず `DELETE_GATE.md` を読む（点検表1枚・これが手順の正）** / feedback_user_confirms_expired / feedback_pre_delete_webfetch_verify / feedback_delete_nonpia_blindspot / feedback_reconcile_drop_unparsed_not_noise / **feedback_soldout_keep_visible** | 「抽選結果発表前」はふみ型で削除禁止／当日公演は翌朝／URLは機械抽出のみ(捏造禁止)／w.pia直販0枠は誤検出／🚨**売り切れは削除せず`mark_soldout.py`で「予定枚数終了」表示に**（削除ゲートに載せない） |
| **新着harvest(ぴあ)** | 自走 | feedback_presale_first_harvest / **feedback_newpool_presale_ratio_gate** / feedback_capture_all_not_select / feedback_harvest_countdown_first / reference_pia_tickets_tool / 🚨**project_pia_presale_caught_up** | 発売前優先・**1バッチ100件**・eventCd総ざらい／🚨**投入前に `python tools/harvest_audit.py` でカバー率と発売前比率を出す**（「発売前が枯れた」は数字で証明してから言う。2026-08-17に音楽カバー率4.7%＝あ行だけで50件埋めた事故）<br>🚨🚨**「発売前を1周したら終わり」で朝を閉じない**＝掘り切ったのは発売前だけで、**受付中(rlsStatus=0101)は10,576件が手つかず**（2026-09-07実測・ぴあ全体で11,547件中6,339ページ登録＝**約55%**）。<br>🚨🚨**1日の投入能力を今日の数字で見積もらない**＝本気で回した日は**261件**（8/27）・234件（8/21）。9月は朝1バッチだけで止めて30〜93件に落ちていた。**261件/日なら残り5,200件は20日で崩せる** |
| **新着harvest(TIGET)** | 🚨**投入は自走・振り分けだけ要ユーザー確認** | **reference_tiget_harvest** / **feedback_oshinavi_concept**（🚨全部載せる＋出す側は載せない） | 🆕2026-09-18から**毎朝のスイープに入る**＝`tiget_harvest.py --stop-known 1`（🆕**--catsを書かない＝葉カテゴリ50個を全部**。9/18夜にユーザー「毎日確認お願いします」／それまでは8個だけで64個中56個を見ていなかった。🚫セミナー4種とジムは回さない＝`CAT_SKIP`） → `build_tiget_entries.py` → 🔒`gate_tiget_slots.py`（exit 0 以外なら投入しない）。🎯**`--stop-known 1` を付ける**（付けないと2,000件を全部引いて1時間）。🆕🚨**2026-09-23＝`inject_tiget.py` に `--same-name-ok` を付ける**（付けないと「同名の登録あり」だけで止めて**別の日の公演を丸ごと落とす**＝96件中88件がこれだった。②「名前×公演日が一致」は今までどおり止まる）。⛔出す側（出店ブース・即売会スペース・参加エントリー・駐車・案内登録）はビルダーが自動で外す。🆕🚨**2026-09-24訂正＝当日支払い・受付前の券種は、券種の下の注記に「受付：… 〜」「受付終了日時：…」がある**（`tiget_harvest` が `start_at/end_at` で拾う）＝締切があれば締切で出す。注記も無い時だけ`validFrom`で「M/D HH:MM発売〜」＋`saleEndUnknown`（公演日を締切に流用しない）。⛔旧「受付期間がHTMLに無い＝締切はどこにも書いていない」は見落としだった（30件56枠が締切不明で出ていた） |
| **新着harvest(ZAIKO)** | 🚨**投入は自走・振り分けだけ要ユーザー確認** | **reference_zaiko_harvest** / **feedback_oshinavi_concept**（🚨全部載せる） | 🆕2026-09-21から**毎朝のスイープに入る**＝`zaiko_harvest.py --detail` → `build_zaiko_entries.py` → `inject_zaiko.py --apply` → 🔒`gate_zaiko_slots.py`（exit 0 以外なら直すまで進まない）→ `heal_zaiko.py --apply` → 番人で0を確かめる。🚨**番人は自分で個別ページを引く**（harvestの--detailは未登録分しか引かない＝流用すると突合できない）。🚨データは Inertia の `<script data-page="app">` の**中身**（属性値を読むと "app" が返る）。⛔`Live` はジャンルでなく形式の札＝写さない。🎯AKB48劇場・声優公演・クラブ／DJが入る＝**1時間で未登録39件増**＝毎日効く |
| **🆕同じ対戦の試合・吉本の出演者（1/2〜）** | 自動（prepush の中） | **feedback_same_matchup_one_card** | `tools/merge_games.py`＝日だけ違う試合を1枚に（残り0を確認）／`tools/fix_fany_cast.py`＝吉本の出演者と開演時刻を売り場のいまにそろえる（その日の tmp/fany_gate_MMDD.json がある時だけ・「手で見る」は tmp/fany_cast.txt） |
| **新着harvest(FANY)** | 🚨**投入は自走・振り分けだけ要ユーザー確認** | **reference_fany_ticket** / **feedback_oshinavi_concept**（🚨全部載せる） | 🆕2026-09-21夜から**毎朝のスイープに入る**（ユーザー「うん、入れて」）＝`fany_harvest.py --from 今日 --to 半年後` → `build_fany_entries.py` → `inject_fany.py`（調べる）→ `--apply` → 🔒`gate_fany_slots.py --src 同じ一覧` → 🔧`heal_fany.py --src 同じ一覧 --apply` → 🔒番人をもう一度（残りは今日の公演だけのはず）。🎯**発売前は登録の2.5%しか無い**＝一覧に出た時にはもう先行が始まっている＝**出た直後に拾うのが勝負**。🚨完売を一覧で判定しない（「予定枚数終了」の文言が無い）／1公演＝1エントリ（出演者が日替わり）／`inject_fany.py` は同じ名前の控えを上書きする／heal_fany は tickets だけ差し替え・一覧に無い公演と印なしの枠が消える件は触らない |
| **新着harvest(e+/楽天/ローチケ)** | 🚨**投入は自走・振り分けだけ要ユーザー確認**（2026-09-05更新） | **feedback_nonpia_user_eyes_until_gate** / **feedback_check_on_oshinavi_not_tables** / reference_eplus_harvest / reference_eplus_machine_parse / project_eplus_harvester_bug_and_qc | 🚨🚨**確認用の表を作らない＝機械ゲートを通したら新着タブに載せる。ユーザーはそこで実物を見る**（2026-09-05「表はいらない／普通に新着に載せて」）。🚨**投入前に `python tools/gate_eplus_slots.py <built.json>` を必ず通す**＝**実ページの枠数とビルドの枠数を全件突合**（2026-08-30 新設。抽選プレオーダーが丸ごと落ちていたのをユーザーが画面で発見＝機械ゲートが1つも無かった）。exit 0 以外なら投入しない。🚨**再ビルドは index.html を投入前バックアップに戻してから**（投入済みのままだと自分自身を既存と判定して0件になる）。あわせて `reconcile_eplus.py --ids` を通す（8項目・FAILなら投入しない）。各公演-P個別URL必須／発売中≠発売前／JSON-LDが源／撮影会除外／**同日同会場で時刻違いはバッジに時刻**／「先行」は条件つきか裏取り<br>🆕🏷**2026-09-23＝e+もジャンルを出している**＝投入したら `python tools/eplus_genre.py --apply` を回す（個別ページの `/sf/live/<slug>` が売り場の分類。**3秒間隔**＝0.4秒だと503で半分落ちる）。対応表に無いカテゴリは触らず報告＝黙って musicetc に倒さない |
| **新着投入(genre:new化)** | 自走 | feedback_zero_error_pipeline / feedback_url_first_on_new_add / reference_reconcile_pia_tool / feedback_badge_date_full_form | 🆕push前は gate_badge_render.py（画面のバッジの日付・時刻・9/28夜）／投入前check_badges＋reconcile --new／URL全件fetch／二段構えゼロエラー |
| **🔒投入後の新着プール** | — | **feedback_new_list_order_lock** / **feedback_candidate_list_stable_numbering** / feedback_new_order_array | 🚨🚨**丸ごと作り直さない＝id/番号振り直し禁止。個別直しは現物編集(id据え置き)**／削除は欠番／並びはid昇順固定 |
| **新着の振り分け** | 自走（A/B/C必須） | feedback_new_pool_ok_before_assign / project_vendor_genre_autoassign / feedback_genre_both_when_unclear | 🚨**2026-08-16に「ユーザーの『振り分けて』明示後のみ」は失効**＝上のゲート表のとおり**別エージェントの独立再導出＋リンクを残す**で自走OK（この行が古いまま残っていたのを 2026-09-09 に直した）。ぴあカテゴリは再分類しない／**迷う件はその件だけプールに残して聞く**／ぴあ以外は振り分けだけユーザー確認後<br>⚠️`.claude/hooks/assign_approval.ps1` は今も「ユーザーが振り分けてと言った日だけ解錠」の設計なので鳴るが、エージェント検証を通した振り分けは正当（番人の作り替えは宿題） |
| **隠れ枠ヒール** | 自走 | feedback_harvest_today_sale_enddate / feedback_wpia_direct_sale_trap | 毎朝＋昼／startDate==dateは隠れ枠／w.pia直販は削除NG要目視 |
| **エントリ修正/統合** | 自走 | feedback_tour_consolidate / feedback_tour_per_ticket_url / feedback_bundle_full_rederive / feedback_multiwindow_webfetch_verify | ツアーは1エントリ／各公演に個別URL／全URL開いて再導出 |
| **表示・並び順いじる** | 要確認 | feedback_display_order / feedback_display_rules / feedback_ask_what_user_sees | 本日発売は一日中先頭／写経検証NG(実物eval)／「直ってない」は画面の実物を1つ聞く |
| **X投稿** | 選定は自走／**文面は要確認** | 🚨🚨**まず feedback_x_post_method_0825 を全文Read（これが決定版・字数も締めもここで決まる）** / project_sns_promotion / **feedback_x_pick_bigname_miss** / feedback_model_routing_fable / feedback_x_link_oshinavi_only / feedback_x_no_link_spam / feedback_x_deadline_vs_presale_by_genre | 🚨**2026-08-17変更＝選定はユーザーに聞かない。Xフォロワー多い順で上位4本＋まとめ1本・着手は早く（夜まで待たない）・文面まで作っておく**／説明書かない・気持ちの代弁／URLは素のoshinavi.jp／ツアー名は公式裏取り／文字数機械カウント／フォロワー数はポスト数・Instagramと取り違えない・取れなければ「取れなかった」と書く |
| **push** | 🚨**自走・承認不要（朝昼夜とも）** | feedback_push / feedback_selfrun_gates_only_two / project_netlify_credits | 🆕🚨**2026-09-24＝push直前の最後に `python tools/compact_events.py --apply`**（EVENTSを1件1行に詰める・約4.4MB減・中身は同じ。他の道具は indent=2 で書き戻すので、build_ai_page のあと・commitの直前に回す）。1日3回（朝昼夜の便ごと）・便の中身を直し切ってから・push前に reconcile --new と build_ai_page・**押す予告をしない＝押してから「押した」と報告**（⛔失効＝「1日2回・事前確認・ブラウザチェック」） |

---

## 全行動共通（毎回）
- 保存ルール（除外/非表示/表示順/トーン/ジャンル/削除）は**一行要約で動かず該当memory全文Read→条件(〜の時だけ)まで確認**（feedback_read_full_memory_before_apply）
- 🚨**memoryや手順書に書き足す時は「やること」を必ず先頭に置く**（下の方に書くと実行されない＝2026-08-26ユーザー指摘。新しい決定はいちばん上・古いのは「失効」印をつけて下に残す）
- 出力は日本語・おねえ言葉（feedback_tone_onee / feedback_language）／推測で話さない・裏取り（feedback_no_speculation）／ツール出力捏造禁止（feedback_no_fabricated_output）
- 報告は短く・検索語は縦1列（feedback_short_reports）／エントリ参照はid＋公演名（feedback_entry_name_with_id）
