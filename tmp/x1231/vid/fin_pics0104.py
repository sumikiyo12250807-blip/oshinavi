# 字幕の重なりを1行に・plan.md・commit
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1231/vid/'
p = D + 'mk_0104.py'; t = io.open(p, encoding='utf-8', newline='').read(); a = "rows += more('new', {74246, 74253, 74255})\n"
if 'seen_ = set()' not in t:
    assert t.count(a) == 1
    t = t.replace(a, a + "rows.sort(key=lambda r: r['time']); seen_ = set(); keep_ = []\nfor r in rows:                                          # 同じ公演の券種ちがいで時刻だけ違う行は、いちばん早い1行に\n    k_ = (tuple(sorted(r['ids'])), r['pref'], r['pre'])\n    if k_ not in seen_: seen_.add(k_); keep_.append(r)\nrows = keep_\n")
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
q = 'plan.md'; L = io.open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in L else '\n'; a, b = L.split(nl, 1)
n = ('- 🎬❓ 12/31 9:10 1/4 の2本＝絵は全部そろって組み立て済み・止め絵よし（お笑い 9場面・J-POP 8場面）。残り＝曲2つのダウンロードだけ（すちこの OK 待ち・お笑い a51ba30b-c3d5-4d04-be3f-010ae2f1bd32・J-POP 9d6b2f1e-2458-4636-a32b-a971404f7bea）'
     '→ OK なら落として tmp/video/matome0104o・p/song_full.mp3 に入れ（いまは音のない仮の曲・SONG_IS_SILENT_KARI.txt も消す）→ trial0104.py o・p → asr0104.py で字幕の秒 → SendUserFile＋PushNotification。5分おきの目覚まし c11e9769 は消した')
n2 = '- ✅ 12/31 9:01 TicketDive の2回目＝229枚を振り分け（札は係2人の検索・commit f0144b5a5ac8）＝今朝の合計 644枚・新着の残り 631 ▶ 番人に出た13枚と、札がまだ分からない分 337枚は新着のまま'
io.open(q, 'w', encoding='utf-8', newline='').write(a + nl + n + nl + n2 + nl + b)
io.open(D + 'msg_pics.txt', 'w', encoding='utf-8').write('''12/31 朝（commit だけ）：1/4 発売のまとめ2本の絵の組み立て（新しい見せ方＝ほどけるおみくじの紙・指でかいた星の中から次の絵）と、新着の札の検索の控え

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
F = [D + x for x in os.listdir(D) if x.endswith(('.py', '.md', '.json')) or x == 'msg_pics.txt'] + ['tmp/x1231/' + x for x in ('td_list.py', 'mk_found.py', 'mk_assign31b.py', 'assign31b.py', 'assign31.py', 'genre_A.json', 'genre_B.json', 'genre_found.json')]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_pics.txt', 'plan.md', 'tmp/video/stage_shin0104.py'] + F, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stdout[-300:], r.stderr[-300:])
