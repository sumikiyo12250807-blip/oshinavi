# -*- coding: utf-8 -*-
# Stop フック：5時を過ぎて、その日のアラームを入れた印（.claude/state/alarms_YYYYMMDD.txt）が無ければターンを止める
# 2026-11-22 すちこ「アラームは毎朝かけて、やることやっといてよ」＝早朝の歌詞の合図で始まった日にアラームを1本も入れず 17:30 まで止まった
# 🆕2026-12-03 すちこ「歌詞を作るアラームもつけないと…明日からも忘れないようにシステム作ってね」
#   ＝翌朝 05:23 の歌詞のアラームは夜の便で入れる決まりだったが、12/2 夜は会話が途中で要約されて入らず、12/3 朝に歌詞が出なかった
#   ① 印に「翌朝 05:23 歌詞」の行が無ければ止める（朝のアラーム一式と一緒に、翌朝の分も朝のうちに入れる）
#   ② 6:30 を過ぎて、4日後発売のまとめの歌詞（tmp/xMMDD/vid/suno_*_<4日後MMDD>.txt）が無ければ止める
#      （休みの日は .claude/state/lyrics_skip_YYYYMMDD.txt を置く＝すちこが「お休み」と言った日だけ）
import datetime, glob, json, os, sys
try:
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    pass
now = datetime.datetime.now()
if now.hour < 5:
    sys.exit(0)
try:
    data = json.load(sys.stdin)
except Exception:
    data = {}
if data.get('stop_hook_active'):
    sys.exit(0)
root = 'C:/Users/user/oshinavi/'
st = root + '.claude/state/'
ymd = now.strftime('%Y%m%d')
mark = st + 'alarms_%s.txt' % ymd
LIST = ('10:07 記事3本／（月・木）10:37 ファンクラブ／13:07 抜き打ち30件／昼の便＋昼の push（最遅の当日発売＋30分・15:30まで）／14:37 数字の日報／16:07 X 準備／18:47 予約／'
        '19:45 夜の push（X 投稿の前）／20:03 Gmail／20:47 TikTok／22:07 夜の便（commit だけ）＋夜通し／23:43 番人／🎵翌朝 05:23 歌詞（4日後発売のまとめ2本）／'
        '🎫翌朝 07:05 カンフェティ／17:17 SNS の文と表紙／平日 07:37 昼の鎖')
if not os.path.exists(mark):
    sys.stderr.write(('🚨 今日のアラームがまだ入っていません（%s）。\n'
                      '   CronCreate（one-shot）で今日の予定を全部入れる＝%s\n'
                      '   入れたら CronList で数を確かめ、%s に入れた時刻を書く（翌朝の歌詞は「翌朝 05:23 歌詞」の行）。\n'
                      '   （memory feedback_noon_heal_missed_twice の 11/22 の項）') % (now.strftime('%H:%M'), LIST, mark))
    sys.exit(2)
txt = open(mark, encoding='utf-8', errors='replace').read()
if '05:23' not in txt:
    tm = now + datetime.timedelta(days=1)
    sys.stderr.write(('🚨 翌朝 05:23 の歌詞のアラームが今日の印に無い（%s）。\n'
                      '   CronCreate（one-shot・cron "23 5 %d %d *"）で「4日後発売のまとめ2本（お笑い・J-POP）の歌詞を 6:30 までに出す」を入れ、\n'
                      '   CronList で確かめてから %s に「翌朝 05:23 歌詞」の行を足す（12/3 すちこ「歌詞を作るアラームもつけないと」）。') % (now.strftime('%H:%M'), tm.day, tm.month, mark))
    sys.exit(2)
# 🆕2026-12-15夜 すちこ「6時からのところはまだ見に行けてないの？」「どうして忘れちゃうのよ」
#   ＝カンフェティの 06:03 のアラームがこの一覧に無く、電源を切るたびに落ちて 12/6〜12/15 の10日間1度も行かなかった
#   ④ 今日の印に「07:05 カンフェティ」の行が無ければ止める（くり返しのアラームは30分ずれる＝1回きりを毎日つなぐ・🆕12/16 先方のメンテナンス 01:00〜07:00 を避けて 06:01→07:05）
if 'カンフェティ' not in txt:
    tm = now + datetime.timedelta(days=1) if (now.hour, now.minute) >= (7, 5) else now
    sys.stderr.write(('🚨 07:05 カンフェティのアラームが今日の印に無い（%s）。\n'
                      '   CronCreate（one-shot・cron "5 7 %d %d *"）で「python tools/confetti_harvest.py を1本・次の朝の 07:05 も入れる」を入れ、\n'
                      '   CronList で確かめてから %s に「07:05 カンフェティ」の行を足す（12/15 すちこ「明日から毎日お願いね」・memory project_vendor_permission_wait）。') % (now.strftime('%H:%M'), tm.day, tm.month, mark))
    sys.exit(2)
# 🆕2026-12-05夜 すちこ「夜の収集も、声をかけなくてもやって欲しいわ」＝22:07 のアラームまで夜の鎖の道具を作らず、すちこの「夜の収集もね」で始めた
#   ③ 22:30 を過ぎて、今夜の鎖（tmp/xMMDD/night_chainDD.py → night_chainDD.txt）が動き出した印が無ければ止める
# 🆕2026-12-06夜 すちこ「昨日の晩も同じ指摘をしたような気がするの　明日も忘れないようにする対策もしておいて」＝2晩続けて 21時ごろ すちこに言われた
#   ＝鳴らすのを 22:30 → 20:30 に早めた・写すのは tools/mk_night_auto.py の1本（日付を自分で計算）
if (now.hour, now.minute) >= (20, 30):
    chain_log = root + 'tmp/x%s/night_chain%s.txt' % (now.strftime('%m%d'), now.strftime('%d'))
    if not os.path.exists(chain_log):
        sys.stderr.write(('🚨 いま %s＝20:30 を過ぎたのに、今夜の夜の便＋夜通しの収集が動いていない（%s が無い）。すちこに言われる前に始める（12/5・12/6 の2晩続けて言われた）。\n'
                          '   いますぐ python -X utf8 tools/mk_night_auto.py（前の晩の道具を今夜の日付に写す）→ tmp/x<MMDD>/night_chain%s.py を run_in_background で1本 → 02:37・05:17 の見回りを CronCreate。\n'
                          '   集め先は全部のチケット売り場（すちこ 12/6）＝ぴあ・e+・TicketDive・FANY・TIGET・松竹・宝塚・チケボ・ラグビー・チケットペイ・Bリーグ・CoRich・楽天・こくちーず（night_extra）。\n'
                          '   声をかけられるのを待たない（memory project_overnight_harvest・12/5 すちこ「声をかけなくてもやって欲しいわ」）。') % (now.strftime('%H:%M'), chain_log, now.strftime('%d')))
        sys.exit(2)
if (now.hour, now.minute) >= (6, 30) and not os.path.exists(st + 'lyrics_skip_%s.txt' % ymd):
    d4 = now + datetime.timedelta(days=4)
    hits = glob.glob(root + 'tmp/x%s/vid/suno_*_%s.txt' % (now.strftime('%m%d'), d4.strftime('%m%d')))
    if not hits:
        sys.stderr.write(('🚨 6:30 を過ぎたのに、%d/%d 発売のまとめの歌詞（tmp/x%s/vid/suno_*_%s.txt）がまだ無い。\n'
                          '   いますぐ作る＝前の日の lyrics*.py を写す → 読みは係が出典で → 登録と機械で突き合わせ → コピー付きページ → plan.md の「いまの歌詞」→ PushNotification。\n'
                          '   すちこが「お休み」と言った日だけ %slyrics_skip_%s.txt を置く。') % (d4.month, d4.day, now.strftime('%m%d'), d4.strftime('%m%d'), st, ymd))
        sys.exit(2)
sys.exit(0)
