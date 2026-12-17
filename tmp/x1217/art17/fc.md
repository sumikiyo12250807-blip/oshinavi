# 12/17 記事3本 独立ファクトチェック（fc）

- 書き手の sources.md・brief.md は見ていない。売り場・公式・会館のページを取り直して確かめた（12/17 取得）。
- 「」『』の引用は全部、取ったページの生の文字と機械で照らした（HTMLのコメントは除いた）。そのまま一致しなかったのは1つだけ（杉山の山口の公演名・下の🟡）。
- 曜日は Python の datetime で確かめた。記事の曜日はすべて合っている（3/22(月・祝)＝春分の日の振替休日で、e+ の表示も「月・祝」）。

---

## 杉山清貴（sugiyama.md）

### 🔴
- 記事の文：「12/19(土) 9:00から会館の発売サイトで売り出すわ」（大空町）
  → 正しい内容：12/19(土) 9:00 からの発売は**大空町教育文化会館の窓口での販売（現金のみ）**。同じ日の 13:00 からは電話予約（午前中に売り切れたら電話予約はない）。ネットの発売サイトで売るのではない（公式の「チケット発売サイト」は、案内ページへのリンクのこと）。例：「12/19(土) 9:00から大空町教育文化会館の窓口で売り出すわ（13:00からは電話予約もあるの）」
  → 根拠
  https://ozora-is.art/20270306-2/
  https://www.islandafternoon.com/event-details/sugiyamakiyotaka-acoustic-live-2027-ozoramachihen

### 🟠
- 記事の文：「開場12:45・開演13:30、S席5,000円で、…」（山口）
  → 正しい内容：ぴあの料金は **S席 5,000円・A席 4,000円** の2つ。A席が抜けている。
  → 根拠
  https://t.pia.jp/pia/ticketInformation.do?eventCd=2636635&rlsCd=001

### 🟡
- 記事の文：「その中で「全国ファンへ向けた」活動として挙げられているのが、この弾き語りなのよ。」
  → 公式のプロフィールでは「全国ファンへ向けた」は、弾き語り・ホールのツアー（フルバンド）・ライブハウスの全部にかかる言葉。弾き語りだけを指すように読める。例：「その幅広い活動の始まりに挙げられているのが、この弾き語りなのよ。」
  → 根拠
  https://www.islandafternoon.com/blank
- 記事の文：「三浦和人（みうら かずと）との「杉山清貴＆三浦和人コンサート ～僕らの深夜放送～」よ。」
  → ぴあの公演名とは、＆の文字の幅か空白がずれていて、そのままでは一致しなかった（NFKC で直すと一致）。中身は正しい。読み「みうら かずと」はぴあの読み（ミウラカズト）と合う。
  → 根拠
  https://t.pia.jp/pia/event/event.do?eventCd=2636635
- 記事の文：「全席指定4,500円（税込）」（大空町）
  → 前売の値段。会館のページは「前売4,500円 / 当日5,000円」。「前売」と添えると誤りがない。
  → 根拠
  https://ozora-is.art/20270306-2/

### 合っていた主なところ（根拠だけ）
- 群馬 3/14(日)・昌賢学園まえばしホール（前橋市民文化会館）小ホール・開場14:30／開演15:00、埼玉 3/27(土)・羽生市産業文化ホール 大ホール・同じ時刻、全席指定 8,800円、ぴあ 12/19(土) 10:00 発売、e+ 先着 12/19 10:00〜群馬 3/9(火) 18:00・埼玉 3/22(月・祝) 18:00
  https://t.pia.jp/pia/ticketInformation.do?eventCd=2643693&rlsCd=001
  https://eplus.jp/sf/detail/4632420001-P0030001P021001
  https://eplus.jp/sf/detail/4632440001-P0030001P021001
  https://www.hanyu-bunka.jp/organize/detail.html?id=4833
- 栃木 2/11(木・祝)・振替公演・8,800円・e+ 2/5(金) 18:00 まで・ぴあ 2/7(日) 23:59 まで
  https://t.pia.jp/pia/ticketInformation.do?eventCd=2634807&rlsCd=001
  https://eplus.jp/sf/detail/4596490001-P0030001P021001
- 山口の曲目・「曲目は変更になる場合がございます」・e+ 2/20(土) 18:00・ぴあ 2/20(土) 23:59
  https://t.pia.jp/pia/event/event.do?eventCd=2636635
  https://eplus.jp/sf/detail/4487320001-P0030002P021001
- 大空町 3/6(土)・杉山清貴(Vo.Gt)・高瀬 順(Pf.Cho)・開場14:45／開演15:30・「通常のツアーとは…異なります。」
  https://www.islandafternoon.com/event-details/sugiyamakiyotaka-acoustic-live-2027-ozoramachihen
- 忘年会の配信 12/29(火) 18:00・5,500円・ぴあ 1/6(水) 21:00 まで・アーカイブ 1/6 23:59 まで・「ツアー裏話も聞けるかも！？」
  https://t.pia.jp/pia/ticketInformation.do?eventCd=2645745&rlsCd=001
  https://www.islandafternoon.com/what-s-new/2026%E6%9D%89%E5%B1%B1%E6%B8%85%E8%B2%B4%E3%82%AA%E3%83%A1%E3%82%AC%E3%83%89%E3%83%A9%E3%82%A4%E3%83%96%E5%BF%98%E5%B9%B4%E4%BC%9A%E7%94%9F%E9%85%8D%E4%BF%A1%EF%BC%81%EF%BC%81
- 『見上げた春の空』＝2026.4.22 配信・ソロデビュー40周年
  https://www.islandafternoon.com/blog
- 埼玉の会場の紹介文の引用・ツアー名「杉山清貴 acoustic solo tour 2027」
  https://www.hanyu-bunka.jp/organize/detail.html?id=4833

### 記事・登録・売り場の食い違い
- 大空町の公演は OSHINAVI に登録がない。売り方は会館の窓口（現金）と電話予約だけで、ネットの売り場がない（記事には書いてあるが、カードにできる売り場の URL がない）。

---

## HEESEY（heesey.md）

### 🔴（記事ではなく OSHINAVI の登録が売り場と違う）
- 記事の文：「イープラスは先着順で、香川はR9年 3/25(木) 23:59まで…受け付けるわ。」
  → 記事は正しい（e+ 香川の「先着★一般発売」12/19(土) 10:00〜3/25(木) 23:59）。**OSHINAVI の 54268 HEESEY には、香川の e+ 一般発売の枠がない**（香川は抽選プレオーダー（終わった受付）だけ）。
  → 根拠
  https://eplus.jp/sf/detail/1353020001-P0030074P021001
- 記事の文：「ぴあでは、香川・広島・愛知・大阪の一般発売が12/19(土) 10:00から始まるの。」
  → 記事は正しい。**OSHINAVI のぴあのカードで、一般発売 12/19 10:00 の枠があるのは 48613（愛知）だけ**。53877（香川）・52406（広島）・53878（大阪）は終わったプレリザーブの枠だけ。
  → 根拠
  https://t.pia.jp/pia/event/event.do?eventCd=2643333
  https://t.pia.jp/pia/event/event.do?eventCd=2641124
  https://t.pia.jp/pia/event/event.do?eventCd=2643500
  https://t.pia.jp/pia/event/event.do?eventCd=2643584

### 🟠
- 記事の文：「㊟東京の浅草花劇場は、主催のSOGO TOKYOが「※一般発売は未定です。」と案内しているの。」
  → 公式サイトでは SOGO TOKYO は「公演に関するお問い合わせ」先で、「主催」とは書いていない。SOGO TOKYO のページにも主催の表示はない。例：「東京の浅草花劇場は、SOGO TOKYOが「※一般発売は未定です。」と案内しているの。」
  → 根拠
  https://www.heesey.com/information/260911/
  https://sogotokyo.com/live_information/detail/3111

### 🟡
- 記事の文：「ソロでは、これまでにアルバム「YOU SAY HEESEY」「ODYSSEY」「33」を出しているのよ。」
  → 公式の作品一覧のアルバムには、この3枚のほかにセルフカバーの『TYO YEARS』（2021年）もある。「これまでに」と言うなら抜けがある。例：「ソロのオリジナルアルバムは「YOU SAY HEESEY」「ODYSSEY」「33」の3枚なの。」作品を並べるのが「経歴」の決まりに触れないかも見てほしい。
  → 根拠
  https://www.heesey.com/discography/
  https://www.heesey.com/profile/

### 合っていた主なところ（根拠だけ）
- ツアー名・5会場の日付と開場開演・スタンディング 7,700円・東京だけ2階指定席 8,800円・ドリンク代別・サポートメンバー（ONOCHIN・おおくぼけい・CHARGEEEEEE…）・引用4つ・一般発売の「販売予定枚数が…」
  https://www.heesey.com/information/260911/
- 誕生日 4/19（4/17 が「前々日」）
  https://www.heesey.com/profile/
- 読み「ひろせ ひーせ よういち」＝ぴあの読み（ヒロセヒーセヨウイチ）
  https://t.pia.jp/pia/event/event.do?eventCd=2643584
- e+ 広島 3/25(木) 18:00・大阪 4/1(木) 18:00 まで（愛知・東京は e+ の一般発売なし＝記事も書いていない）
  https://eplus.jp/sf/detail/1353020001-P0030075P021001
  https://eplus.jp/sf/detail/1353020001-P0030077P021001
  https://eplus.jp/sf/detail/1353020001-P0030076P021001
  https://eplus.jp/sf/detail/1353020001-P0030078P021001
- 東京はぴあも一般発売なし・SOGO TOKYO「※一般発売は未定です。」
  https://t.pia.jp/pia/event/event.do?eventCd=2643690
  https://sogotokyo.com/live_information/detail/3111

---

## 将棋（shogi.md）

### 🟠
- 記事の文：「前夜祭と大盤解説会は1人5枚まで、多面指し指導将棋は1人1枚までよ。」
  → 中身はぴあ・静岡市のページと合う。ただ、買える枚数の上限は「購入の条件」にあたるので、決まりでは書かない側。この1文は抜くのがよい。
  → 根拠
  https://t.pia.jp/pia/event/event.do?eventCd=2641565
  https://www.city.shizuoka.lg.jp/s9635/s012507.html

### 🟡
- 記事・登録の食い違い（記事ではなく登録）：OSHINAVI 67738 の会場欄が「全国ツアー（浮月楼／静岡音楽館AOI）」。静岡だけで開く催しなので「全国ツアー」の言葉は合わない。

### 合っていた主なところ（根拠だけ）
- 名称・A級順位戦の説明の引用2つ・「徳川慶喜公の屋敷跡「浮月楼」」・3/3(水) 9時から・「一般の方は観覧いただけません。」・家康公と大橋宗桂・「名人制度がここに始まったとされています。」・「将棋名人制度発祥の地」
  https://www.city.shizuoka.lg.jp/143_000264.html
- 前夜祭 3/2(火) 18:30〜20:30・本館2階「月光の間」・「対局棋士10名ほか」・15,000円（食事・記念手拭い付き）・定員90人・抽選 12/21(月) 11:00〜1/15(金) 23:59・一般 1/26(火) 10:00
  https://www.city.shizuoka.lg.jp/s9635/s012504.html
- 多面指し指導将棋 3/3(水) 10:30〜11:45・7階講堂・4人の棋士と段位・3,000円・定員16人（棋士1名5名・女流各3名）・「棋士はご希望に沿えない場合があります。」
  https://www.city.shizuoka.lg.jp/s9635/s012507.html
- 大盤解説会 3/3(水) 14:00〜・8階ホール・出演棋士と役と段位・1階4,000円／2階3,500円・定員507人・「終局が深夜となる可能性がある」・「※段位等は11月末時点…」
  https://www.city.shizuoka.lg.jp/s9635/s012506.html
  https://t.pia.jp/pia/ticketInformation.do?lotRlsCd=68999
- ぴあの抽選3つ 12/21(月) 11:00〜1/15(金) 23:59・一般 1/26(火) 10:00
  https://t.pia.jp/pia/event/event.do?eventCd=2641565
- 挑戦1名・降級2名・持時間 各6時間
  https://www.shogi.or.jp/match/junni/2026/85a/index.html
- 読み：藤井聡太（フジイソウタ）・青野照市（アオノテルイチ）・福崎文吾（フクサキブンゴ）・勝又清和（カツマタキヨカズ）・澤田真吾（サワダシンゴ）・藤井奈々（フジイナナ）＝ぴあの棋士ページの読みと全部合う
  https://t.pia.jp/pia/artist/artists.do?artistsCd=H6210036
  https://t.pia.jp/pia/artist/artists.do?artistsCd=PB190018
  https://t.pia.jp/pia/artist/artists.do?artistsCd=PB190019
  https://t.pia.jp/pia/artist/artists.do?artistsCd=PB190024
  https://t.pia.jp/pia/artist/artists.do?artistsCd=QB200003
  https://t.pia.jp/pia/artist/artists.do?artistsCd=QB200004

---

## 決まりの違反の見回り（3本とも）
- 「ぶん」「の分」：将棋の「ふくさき ぶんご」（人名の読み）だけ＝対象外。
- 「手帳」・ローチケ／ローソンチケット・締めの「浴びて」・書き手の事情・推測の言い回し・経歴の年譜・スタッフの羅列・会場の禁止事項：見当たらない。
- 入場や購入の条件：将棋の枚数の上限だけ（上の🟠）。
- その日にしか正しくない文・今回でない受付を売っているように読める書き方：見当たらない（将棋の一般販売 1/26 は「これから」と分かる書き方）。
