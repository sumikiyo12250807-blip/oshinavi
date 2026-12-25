# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「いいわね　んじゃそれで」→ 曲2本ずつ・見本の絵 を plan.md に残す
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
s = io.open('plan.md', encoding='utf-8', newline='').read()
a = '・オチはひつじが押し入れのこたつに居つく、に直して見せた＝❓すちこの OK 待ち'
assert s.count(a) == 1, s.count(a)
s = s.replace(a, '・オチはひつじが押し入れのこたつに居つく、に直して見せた → ✅ 12/26 朝 すちこ「いいわね　んじゃそれで」'
  ' ▶ 曲（Suno）＝お笑い https://suno.com/song/948842c0-d65c-4428-b28b-082b06e2a06b ／ https://suno.com/song/3643c237-df1b-4b00-83fd-9ac2ee497730'
  '・J-POP https://suno.com/song/4ef50f54-82d6-47d4-8b47-746498574b71 ／ https://suno.com/song/92d68e71-52da-4304-b8ff-61ca78374183 ＝❓1曲ずつ選んでもらう（ダウンロードはまだ・残り2回）'
  ' ▶ 見本の絵＝Downloads/oshiire_owarai_1230_mihon2.png（Gemini「馬と大そうじ」）・kage_jpop_1230_mihon2.png（Gemini「夕日の駅とステンドグラスの旅人」）＝❓OK が出るまで残りを描かない'
  '（Suno のスタイルに skank と書くと人の名前と間違われて止まる）')
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
M = D + 'msg_songs1230.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 まとめ2本の曲と見本の絵を plan.md に記録\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'plan.md', D + 'plan_songs1230.py'], capture_output=True).returncode)
