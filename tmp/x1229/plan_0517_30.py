# -*- coding: utf-8 -*-
# 12/30 5:17 の見回り：朝に言う数を plan.md の先頭に → 記録（push しない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
n, w = len(E), sum(e['genre'] == 'new' for e in E)
for e in E:
    if '木村秋則' in (e['name'] + e['artist']).replace(' ', '') or '藤原直哉' in e['name'] + e['artist']: print(e['id'], e['genre'], e['name'], e['dateLabel'], {k: v for k, v in e['links'].items() if v})
L = ('- 🌅 **朝「おはよう」で言う数（12/30 5:17 時点・鎖はまだ動いている＝朝にもう一度数える）**：カード 19508 → %d・新着 1187 → %d（+%d）＝ぴあ 25（前からあるカードと同じ公演の5枚は1枚に＝差し引き +20）・楽天 1・チケットペイ 12・TIGET 99／こくちーず・松竹・宝塚・チケットボード・ラグビーは新しい公演 0\n'
     '  - 5:17 見回り＝鎖は止まっていない・「commit しない」と出た段 0・いま Bリーグ 850/914 試合（失敗 0）＝昨夜はこのあとの番人に 68分かかった → 同じなら 6:00 を過ぎる＝**「ぴあ全体の締切」rest29 all は「朝に渡す」になる見込み**（出たら朝の便で `python -X utf8 tmp/x1229/rest29.py all`＝時刻の決まりが 6:10 までなので中の end を直してから）・CoRich・FANY・イープラスの出演者ページ・TicketDive・県 も残っているか朝に night_chain29.txt を見る\n'
     '  - 朝・昼に見る：松竹の「ミュージカル 三銃士：Reborn」は番人が鳴ってよけた・TIGET の読めなかった15件・こくちーずの「人が見る」58件（tmp/x1229/extra_n/kk_built.json の skipped）＝ほとんど婚活・交流会・研修、見る価値がありそうなのは 藤原直哉 特別講演会・映画「歎異抄をひらく」上映会（小田原）・こくちーずの続きは 6001人目から（全 22518人）\n') % (n, w, w - 1187)
q = io.open('plan.md', encoding='utf-8', newline='').read(); i = q.index('\n') + 1
io.open('plan.md', 'w', encoding='utf-8', newline='').write(q[:i] + L + q[i:])
io.open('tmp/x1229/msg_0517_30.txt', 'w', encoding='utf-8').write('''12/30 5:17 見回り（commit だけ）：朝に言う数と残りの段を plan.md の先頭に

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1229/msg_0517_30.txt', 'plan.md', 'tmp/x1229/plan_0517_30.py', 'tmp/x1229/see0517.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(n, w, 'commit', r.returncode, r.stdout, r.stderr)
