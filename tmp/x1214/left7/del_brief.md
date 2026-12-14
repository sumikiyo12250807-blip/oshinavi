# 12/14 消す前の独立の確かめ（頼み書き）

報告もファイルもすべて日本語で。チケット発売日まとめサイト OSHINAVI に載っている2枚のカードについて、「消すのは誤り」という前提で、まだ載せておくべき理由がないかをゼロから探してください。index.html は直さない（見るだけ）。

## 2枚
1. 上原理生 15th Anniversary concert（八ヶ岳高原音楽堂・2027年4月3日）＝カードの売り場リンクは ぴあ https://t.pia.jp/pia/event/event.do?eventCd=2645904
2. 2026 マーチング祭 横浜FINAL（横浜BUNTAI・2027年1月9日〜11日）＝カードの売り場リンクは ぴあ https://t.pia.jp/pia/event/event.do?eventCd=2691688

## 見ること
- そのリンクの今のページ（生の文字）
- ぴあで名前を探す（`python C:\Users\user\oshinavi\tools\pia_kw_search.py 語 --out C:\Users\user\oshinavi\tmp\x1214\left7\dk_*.txt`）。後継のページ・別の番号のページがないか
- e+（https://eplus.jp/sf/search?keyword=語 の生の文字）・楽天チケット・主催や会場の公式に、いま買える受付や発売の予定がないか
- 1 については、OSHINAVI にすでに同じ日・同じ会場の別のカードがあるか（C:\Users\user\oshinavi\index.html の中を「上原理生」で探す。巨大なので Grep で）。あるなら、同じ公演か別の公演か（公演名・開演の時刻・会場）
- 生のページは `python C:\Users\user\oshinavi\tmp\x1123\art23\get.py URL 出力名 …`（出力名は C:\Users\user\oshinavi\tmp\x1214\left7\draw_*.txt）で取り、4秒おき・1本ずつ。URL を推測で作らない

## 出力
- C:\Users\user\oshinavi\tmp\x1214\left7\del_check.md に、カードごとに「消してよい／消さない（理由）」と確かめた URL を1行に1本
- 取ってきた写し（draw_*）は終わったら全部消す。メールアドレス・電話番号を書かない
- 最後の返答は、カードごとに「消してよい／消さない」とわけを1行ずつ
- Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）
