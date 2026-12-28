# plan.md に 16:07 の X 準備の記録を足す（SNS の行の次）
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
L = s.split(nl); i = next(k for k, l in enumerate(L) if l.startswith('- 🎬 12/28 1/1 の SNS の文と表紙'))
L[i + 1:i + 1] = [
 '- 🐦❓ 12/28 16:1x X 3本（12/29 発売・tmp/x1228/x）＝できた・**すちこの OK 待ち（OK まで予約しない）** 確認ページ https://claude.ai/artifact/JeaG1iLmdKUUmuSECAwLCx （slug 8eea5f89-9e3e-4d52-b65b-c14c9d120c01・version 1798442123-f8d1）・文は all_1229.txt・post/ ▶ 19:31 mat01（主役＝佐賀×仙台89ERS 3/13・14 をまとめのいちばん上・試し2日目・判定 12/29）／19:46 mat02＋動画 oshinavi_1229_owarai_matome_x.mp4／20:01 mat03＋動画 oshinavi_1229_jpop_matome_x.mp4（check_x_video ✅2本）・トレンド8位まで公演の名前なし・ニュースから使えるネタは拾えていない・独立の確かめ 🔴0🟠3🟡3（5件直した・並び順1件はわざと）・ぴあの総ざらい1本目 抜け0・2本目 run_audit29.py が裏で動いている',
 '- ✅ 12/28 16:0x 1/1 発売の SNS の文＝いまの登録と突き合わせ直して差0・作り直していない／⏳ TIGET・FANY の見直し（vendor_sweep_daily）は 12/19 が最後＝今日もまだ・夜に聞くリストの①']
io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L)); print('ok')
