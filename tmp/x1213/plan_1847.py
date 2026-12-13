# -*- coding: utf-8 -*-
# plan.md に 18:47 の予約の照合（まだ予約していない）を1行足す
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
key = '- 🐦 16:0x〜17:1x X 4本（12/14 発売 105件'
assert s.count(key) == 1
nl = '\r\n' if '\r\n' in s else '\n'
line = ('- ⏳ 18:47 予約の照合（12/13）＝X 4本（12/14 発売）はすちこの「予約して」待ちでまだ予約していない＝照合するものなし'
        '・付ける動画 Downloads/oshinavi_1214_owarai_matome_x.mp4・oshinavi_1214_jpop_matome_x.mp4 はある'
        ' ▶ OK をもらったら mk_sched_go.py 19 31（19:31 を過ぎていたら OK の時刻から15分おき）→ 予約一覧で照合' + nl)
s = s.replace(key, line + key, 1)
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
