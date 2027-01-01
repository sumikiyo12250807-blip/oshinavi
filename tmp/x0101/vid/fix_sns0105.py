# 別の係の確かめを受けて2か所直す → 文のページと公開用の index.html → plan.md に記録
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'; N = R + 'tmp/x0101/vid/'
s = io.open(N + 'sns_0105.txt', encoding='utf-8').read()
for a, b in (('字幕では、この日発売の公演に出る人たちを、東京や大阪みたいに県ごとにまとめて流してるわ。', '字幕では、この日発売の公演に出る人たちを流してるわ。いくつもの県で発売がある人が先で、そのあとは東京や大阪みたいに県ごとよ。'),
             ('ASKA はファンクラブ会員の2次抽選先行', 'ASKA はファンクラブの2次抽選先行')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
io.open(N + 'sns_0105.txt', 'w', encoding='utf-8').write(s)
for x in ('sns_page0105.py', 'pub_sns0105.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout, r.stderr[-500:])
h = io.open(N + 'sns0105pub/index.html', encoding='utf-8').read(); print('#oshinavi', h.count('#oshinavi'), '画像', h.count('<img'), '1/4', h.count('1/4'))
p = R + 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'; i = t.index('\n') + 1
io.open(p + '.tmp', 'w', encoding='utf-8', newline='').write(t[:i] + '- 📝 ✅ 1/1 15時台 1/5 発売のまとめ2本の SNS の文（tmp/x0101/vid/sns_0105.txt・別の係の確かめ 🔴0🟠1＝直した）と表紙（Downloads/oshinavi_0105_*_thumb.jpg）をチャットに出した ▶ 残り＝試し動画の OK → 本番の書き出し（1本ずつ）→ 予約の声かけ（TikTok・YouTube。インスタはお休み）' + nl + t[i:])
import os; os.replace(p + '.tmp', p)
p = R + '.claude/state/alarms_20270101.txt'; a = io.open(p, encoding='utf-8', newline='').read()
if '✅済み 15:17' not in a: io.open(p, 'w', encoding='utf-8', newline='').write(a.replace('15:17 ', '✅済み 15:17 ', 1))
