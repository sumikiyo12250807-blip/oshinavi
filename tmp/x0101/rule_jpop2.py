# 1/1 深夜 すちこの言い直し（前の形がいいとは思っていない・毎回おしゃれで目につく）で決まりを直す
import io, sys
sys.stdout.reconfigure(encoding='utf-8')
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/'
P = 'C:/Users/user/oshinavi/plan.md'
def rep(path, old, new):
    s = io.open(path, encoding='utf-8', newline='').read()
    assert s.count(old) == 1, (path, old[:30], s.count(old))
    nl = '\r\n' if '\r\n' in s else '\n'
    with io.open(path, 'w', encoding='utf-8', newline='') as f: f.write(s.replace(old, new.replace('\n', nl)))
    print('直した', path)
R = M + 'feedback_anesan_video_rules.md'
rep(R, '- **J-POP＝お話なし**。', '''- 🚨🚨 続けて すちこ「**前の形がいいとは思ってないから　毎回おしゃれで目につく感じにしてほしい　いいねが少なすぎ　まだ登録者数８人　なかなか増えないし**」＝**お手本は前の動画ではない**。戻すのは「お話をやめて、演奏・踊り・歌にする」ことだけ。服・色・舞台・動き・画面の作りは毎回新しく、おしゃれに、携帯で指が止まる1枚目に。前の動画の道具や絵をなぞらない
- 案を見せる時に「①どこがおしゃれか ②最初の1秒に何が映るか ③前の2〜3本とどこが違うか」を1行ずつ書く（これはあたしの決め方）
- 目標の数字＝YouTube の登録者 8人（2027-01-01 すちこ）・いいねは自分で押した1件がほとんど → ここから増えたかで見る
- **J-POP＝お話なし**。''')
rep(R, '前に通った形＝12/4 K-POP の振り付け・12/9 ハワイのフラ・12/11 ブルーグラスと冬のスケート（[[feedback_video_propose_new_ideas]]）・12/2 ロックバンド。',
    '前にやった物（12/2 ロックバンド・12/4 K-POP・12/9 フラ・12/11 ブルーグラスとスケート＝[[feedback_video_propose_new_ideas]]）は、かぶらないように見返すためのもの＝まねしない。')
rep(M + 'MEMORY.md', '歌詞にも優しさ](feedback_anesan_video_rules.md)（1/1 深夜 すちこ）',
    '歌詞にも優しさ・🚨前の形はお手本にしない＝毎回おしゃれで目につく](feedback_anesan_video_rules.md)（1/1 深夜 すちこ）')
rep(P, '／歌詞に優しさ**（memory', '／歌詞に優しさ／🚨すちこ「前の形がいいとは思ってない・毎回おしゃれで目につく感じに」＝前の動画をなぞらない・YouTube 登録者 8人から**（memory')
