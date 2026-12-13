# -*- coding: utf-8 -*-
# plan.md の先頭に 12/13 夜の引き継ぎを足す（すちこ「メモリ足りなくなると嫌だからいったんクリア」）
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
L = [
 '# ▶▶ 12/13(日)（道具は tmp/x1213）',
 '- 🔁 **引き継ぎ（12/13 20:1x・すちこ「いったんクリアするわ　引継ぎして」）**',
 '  - ✅ push は今日2回とも済み＝昼（07f4f69）・夜 20:03（85477c9・公開の最終更新 12/13 19:56 を 20:07 に確かめた・tmp/x1213/push_pm13.txt）▶ 🚨このあとは明日 12/14 の昼まで commit だけ',
 '  - ✅ X 12/14 発売4本を予約・照合済み（19:31 スポーツ・舞台／19:46 お笑い＋動画／20:01 J-POP＋動画／20:16 主役 仙台89ERS）・タブは閉じた',
 '  - ✅ 12/17 発売まとめ2本＝大きい版は Downloads/oshinavi_1217_owarai_matome.mp4・jpop_matome.mp4（すちこ「動画とってもいい」）・表紙 oshinavi_1217_*_thumb.jpg・SNS の文（独立FC 🟠1＝J-POP は投票ページ2行を除いて16件に直した）https://claude.ai/artifact/GYZc3a6PwLVv3aC7AqTt6H ・インスタ用 15・16 番 ▶ すちこが帰って上げる',
 '  - ✅ 20:03 Gmail＝返事の要るもの0（下の行・未 commit＝22:07 の夜の便で commit）',
 '  - ✅ 昼の鎖 noon13 は 20:02 におわり＝ぴあの見直し 組の取りこぼしを heal（HEAD比べ 消えた0・描画失敗0・commit 済み）▶ 🔎 夜の便で見る：① reconcile_pia --ids の 🚨MISSING 2・💤STALE 2（tmp/x1213/noon13_sw8_rec.txt）② sweep で heal が止めた6件 96・5838・24115・47945・55864・62104 ③ e+ 公演の抜け 70件／読めない26（tmp/x1213/noon13_tour.txt・gate_eplus_tour_shows --third rc 1）④ reconcile_eplus --third が rc 1 だったわけ（noon13_rec_eplus.txt）⑤ 夜通しの番人の残り7件（下の 17:2x の行＝手で見る4件・ぴあの URL が消えた3件は pia_kw_search）',
 '  - ⏰ このあと：20:47 SNS/TikTok の声かけ（12/17 の2本を上げたか聞く・数字の日報の TikTok はすちこが Studio を開いたら）／22:07 夜の便（commit だけ・夜通しの鎖を回す）／23:43／12/14 05:23 歌詞 ▶ 🚨/clear でアラームが消えていたら CronCreate で入れ直す',
 '  - ⏳ すちこの返事待ち：記事3本（12/12・https://claude.ai/artifact/7qCtZvmodW7KxqaBj1XnyB）の OK／vendor_sweep_daily はすちこが `! python tools/vendor_sweep_daily.py`（TIGET の消す候補は売り場の生のページで確かめてから）',
 '  - ❓🌙 お疲れ様で聞く：47982／65972 を畳むか・64307 のジャンル・Suno の残りとペース・31897 大阪の e+ の枠・カミサマパレードの行（県が空）',
 '',
]
s = nl.join(L) + nl + s
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
