# 12/27 23:3x 再起動の引き継ぎ：目覚まし7本の全文を会話の記録から写す → plan.md の先頭に引き継ぎ＋夜の便の締め → 目覚ましの一覧 → commit の文
import io, json, os
J = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/7160f805-6d68-4d14-845a-be62b44ac08c.jsonl'
WANT = ['43 23 27 12 *', '7 1 28 12 *', '37 2 28 12 *', '17 5 28 12 *', '23 5 28 12 *', '13 9 28 12 *', '47 11 28 12 *']
got = {}
for line in io.open(J, encoding='utf-8', errors='replace'):
    if '"CronCreate"' not in line: continue
    try: c = json.loads(line).get('message', {}).get('content')
    except Exception: continue
    if not isinstance(c, list): continue
    for b in c:
        if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('name') == 'CronCreate':
            i = b.get('input', {})
            if i.get('cron') in WANT: got[i['cron']] = i.get('prompt', '')
A = 'tmp/x1227/alarms_handover_2330.md'
io.open(A, 'w', encoding='utf-8').write('\n\n'.join('## cron: %s（1回きり）\n%s' % (w, got.get(w, '（全文が見つからない）')) for w in WANT) + '\n')

src = io.open('tmp/x1227/note_2207.py', encoding='utf-8').read()
ns = {}
a = src.index('L = ['); b = src.index("if '22:1x")
exec(src[a:b], ns)
night = ns['L']
HEAD = '# 🔁 12/27 23:3x 再起動の引き継ぎ（すちこ「引継ぎして再起動する」）'
H = [HEAD,
 '- ▶ 戻ったら最初に（この順・済んだらこの見出しに ✅ を付ける）',
 '  1. 夜通しの鎖を1本だけ裏で起こす＝`python -X utf8 tmp/x1227/night_chain27.py`（23:3x に止めた＝0:30 待ちのままで、売り場はまだ1つも読んでいない・0:30 前なら待つ・過ぎていたらすぐ始まる・push なし）。先に night_chain27.txt を見て、動いているなら起こさない',
 '  2. 目覚ましを入れ直す＝全文は tmp/x1227/alarms_handover_2330.md（12/27 23:43・12/28 1:07・2:37・5:17・5:23・9:13・11:47）。過ぎた時刻の分は、その場でやる。入れたら CronList で数える',
 '  3. 12/28 の残りの目覚まし（記事3本 10:07・月曜 10:37 ファンクラブ見回り・13:07 抜き打ち・13:37 昼の便・14:37 日報・15:17 SNS の文・16:07 X 準備・18:47・19:45・20:03 Gmail・20:47・22:07・翌朝 5:23）は朝の便で入れる',
 '- 🚨 もうやらない・聞かない：12/27 の push は2回とも済み（13:39・19:54）＝今夜は commit だけ・次の公開は 12/28 昼／12/30 発売の動画はすちこが予約済み／12/31 発売の動画2本は書き出し・送付・文と表紙まで済み（すちこが 12/28 の朝に予約する）',
 '- 🌅 12/28 の「おはよう」で一言：大晦日の2本は Downloads/00_今日のインスタ用（43 J-POP・44 お笑い）にそろっている・耳では聞けていないので予約の前に一度通して聞いてほしい・文 https://claude.ai/artifact/MFhgQ3GcJSWup22hKz2ASd']
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s[:3000] else '\n'
if HEAD not in s:
    new = nl.join(H + night) + nl + s
    io.open(p + '.new', 'w', encoding='utf-8', newline='').write(new); os.replace(p + '.new', p)
io.open('.claude/state/alarms_20261227.txt', 'a', encoding='utf-8').write('（12/27 23:3x 再起動＝目覚ましは全部消える・入れ直しは tmp/x1227/alarms_handover_2330.md）\n')
io.open('tmp/x1227/msg_2330.txt', 'w', encoding='utf-8').write('12/27 23:3x 再起動の引き継ぎ（commit だけ）：予定表の先頭に戻ったあとの手順と夜の便の締め・目覚まし7本の全文\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n')
print('目覚まし', len(got), '/ 7'); print(io.open(A, encoding='utf-8').read())
print('\n'.join(io.open(p, encoding='utf-8').read().split('\n')[:13]))
