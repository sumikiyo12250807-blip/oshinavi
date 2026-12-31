# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
p = 'plan.md'
b = io.open(p, encoding='utf-8', newline='').read()
i = b.index('\n') + 1
L = ['- 🔁 **12/31 20:3x 再起動の直前（ここから読む）** ① 裏の仕事なし・鍵なし・commit 済み ② 下の「夜通しの予定表」の鎖をすぐ裏で1本起こす ③ 目覚ましを入れ直す＝22:07 夜の便／23:43 見回り／1/1 2:37・5:17 見回り（5:17 は CD の台帳の apply も）／5:23 歌詞／9:13 Gemini／11:47 仙台89ERS（1/1 のほかの分＝7:37 朝の便・10:07 記事3本・13:07 抜き打ち・13:37 昼の便と push・14:37 日報・15:17 SNS の文・16:07 X 準備・18:47 X の予約・19:45 夜の push・20:03 Gmail とおっちゃん・20:17 夜通しの支度 は朝の便で入れる）',
     '  - 🎬 1/4 発売の動画2本の説明文を 20:3x にチャットで渡した（TikTok・YouTube・予約する日は 1/3 と伝えた）＝**予約できたかはまだ聞いていない**。1/1〜1/3 の6本は予約済み',
     '  - 📌 1/1 朝の便で：新着 74524〜74846 の振り分け（写し元 tmp/x1231/assign31.py）／1/1 夜の X の動画は oshinavi_0102_*_x.mp4／vendor_sweep_daily.py は今日まだ（すちこが `!` で打つ）']
b = b[:i] + ''.join(x + '\r\n' for x in L) + b[i:]
with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(b)
subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1231/msg_hand.txt', 'tmp/x1231/handover31.py', 'tmp/x1231/handover31b.py'], check=True)
