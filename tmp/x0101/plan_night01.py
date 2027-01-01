# 今夜の予定表と目覚ましの控え（1回だけ回す）
import io, os
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
h = '- 📮 ✅ 1/1 20:03 Gmail の見回り'; assert s.count(h) == 1 and '1/1 夜通しの予定表' not in s
t = ['- 🌙 **1/1 夜通しの予定表**（鎖 tmp/x0101/night_chain01.py・記録 night_chain01.txt・20:2x に裏で1本起こした＝二重に起こさない・0:30 まで自分で待つ・見回り 2:37／5:17・push なし・はじめの数 カード 19466・新着 632・土曜の朝＝ぴあのメンテナンスなし）',
     '  1. 今日発売のぴあ night_0101 → 2. ぴあの取りこぼし7枚 rest01 sweep（9434・61048・66442・66579・52359・26959・69233）→ 3. ぴあ発売前 night_collect01 → 4. 発売中の足りない分 night_onsale01 → 5. 楽天 → 6. こくちーず → 7. e+ の直し rest01 epfix → 8. 買える枠0 zero_night01 → 9. 売り場7つと CoRich・TicketDive night_more01（ゆうべ3時間半）→ 10. FANY → 11. e+ overnight_0101 → 12. 県 → 13. e+ の公演の抜け rest01 eptour（約4時間・4:00 までに始められなければ平日の昼 1/4 へ＝たぶんそうなる）',
     '  - 今夜入れていない物：ぴあ全体の締切（1/1 の昼にやった）・CD さがし（ゆうべ Amazon が続けて読めなくなって止まった・338組で CD 2件）・CoRich の発売日の見直し（ゆうべやった）',
     '  - 1/2 の目覚ましは全部入れた（.claude/state/alarms_20270102.txt）＝朝の便で二重に入れない',
     '- 📱 1/1 20:2x すちこ「あれ？ 何も変わってないわよ カレンダーもマイ推しも載ってない」→ 本番を幅 390 で開いて確かめた＝「♥ マイ推しを見る」は検索窓の下に出ている・名前のページのボタンも出ている・サイトの置き方は毎回新しい画面を出す設定 ▶ 伝えた＝最終更新の時刻を見る（19:47 より前ならホーム画面のアプリが古い画面を覚えている→閉じて開き直す）・「入れる」ボタンは名前のページだけ・カレンダーはまだ見本だけ ▶ **返事待ち（どの時刻が出ていたか）**']
i = s.index(h); io.open(p, 'w', encoding='utf-8', newline='').write(s[:i] + nl.join(t) + nl + s[i:])
q = '.claude/state/alarms_20270101.txt'; a = io.open(q, encoding='utf-8').read()
for k in ('13:07 抜き打ち', '13:37 昼の便', '16:07 X 準備', '18:47 X の予約', '19:45 夜の push', '20:03 Gmail', '20:17 夜通し'):
    assert a.count('\n' + k) == 1, k; a = a.replace('\n' + k, '\n✅済み ' + k)
a = a.replace('\n15:37 週末', '\n✅出さない（11/13 に失効） 15:37 週末')
io.open(q, 'w', encoding='utf-8').write(a.rstrip('\n') + '\n1/2 の分は全部入れた → alarms_20270102.txt\n')
q = '.claude/state/alarms_20270102.txt'; assert not os.path.exists(q)
io.open(q, 'w', encoding='utf-8').write('''02:37 夜通しの見回り
05:17 夜通しの見回り
05:23 歌詞（1/6 発売のまとめ2本）
07:37 朝の便
09:13 Gemini の日替わり
10:07 記事3本
11:47 仙台89ERS
13:07 抜き打ち30件
13:37 昼の便＋昼の push
14:37 数字の日報
15:17 SNS の文と表紙
16:07 X 準備
18:47 X の予約
19:45 夜の push
20:03 Gmail の見回りとおっちゃん
20:17 夜通しの支度（1/3 の分もここで入れる）
22:07 夜の便（commit だけ）
23:43 見回り
翌朝 05:23 歌詞（1/3 朝・1/7 発売のまとめ）
（全部 1/1 20:2x に入れた＝二重に入れない・土曜＝昼の集めの鎖は回さない）
''')
io.open('tmp/x0101/msg_night01.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ）：夜通しの支度（今夜の道具・予定表・1/2 の目覚まし）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
