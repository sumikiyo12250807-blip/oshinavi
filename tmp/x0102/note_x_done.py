# X 3本の予約済みを plan.md と目覚ましの一覧に書く（1回だけ）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('- 🌙 1/2 17:13'); L = '- 🐦 ✅ 1/2 夕 今夜の X 3本を予約した（すちこ「XOK」）＝19:31 スポーツ・おでかけ・舞台／19:46 お笑い（動画）／20:01 音楽（動画）・予約の一覧で3本の時刻と動画を見た。18:47 の目覚ましは消した。🚨道具の月の確かめは「Dec|12月」のままだった→「Jan|1月」に直した（mkjs.py・次に写す時は2月に注意）'
s = (s[:i] + L + nl + s[i:]).replace('▶ すちこの OK 待ち → 18:47 に予約 19:31', '▶ OK・予約済み 19:31', 1)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
p = '.claude/state/alarms_20270102.txt'; a = io.open(p, encoding='utf-8', newline='').read()
if '✅済み 18:47' not in a: io.open(p, 'w', encoding='utf-8', newline='').write(a.replace('18:47 X の予約', '✅済み 18:47 X の予約', 1))
io.open('tmp/x0102/msg_xdone.txt', 'w', encoding='utf-8').write('1/2（commit だけ）：今夜の X 3本を予約した控え\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE\n')
