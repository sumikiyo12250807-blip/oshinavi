# -*- coding: utf-8 -*-
# 12/29 記事3本（フラワーカンパニーズ・LISANI!TOKYO 2027・有村竜太朗）の dump・頼み書き・check・独立の確かめの頼み書きを 12/28 から写す
import io, re
R = 'C:/Users/user/oshinavi/tmp/'
O, N = R + 'x1228/art28/', R + 'x1229/art29/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(n, s):
    for w in ('x1228', 'art28', 'ondon', 'ハンバート', 'M-1', 'm1tour', '桜木'):
        assert w not in s, (n, w)
    io.open(N + n, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1228\\art28', 'x1229\\art29').replace('x1228/art28', 'x1229/art29').replace('12/28 記事3本', '12/29 記事3本').replace('art28', 'art29')
d = mv(rd(O + 'dump.py')); a = d.index('KEYS = '); b = d.index('\n', a)
d = d[:a] + "KEYS = {'flowercompanyz': r'フラワーカンパニーズ', 'lisani2027': r'LISANI|リスアニ', 'arimura': r'有村竜太朗'}" + d[b:]
wr('dump.py', d); exec(compile(d, 'dump', 'exec'))
s = mv(rd(O + 'brief.md')); i = s.index('## 3本'); j = s.index('- どれか1本の中身が')
s = s[:i] + r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1229\art29\<slug>.md）
1. flowercompanyz.md ＝フラワーカンパニーズの全国ツアー（ツアー名は公式で確かめる・登録には 2026年10月24日〜R9年 4/18 とある）（peek.txt の 39382 ほか）。今回の発売＝登録に R9年 1/9 から始まる枠がある（どの会場か・抽選か先着かを売り場で確かめる）。もう終わった公演をこれからの公演のように書かない。これからの会場を漏れなく・会場ごとの日時・料金・ドリンク代。ツアーの趣旨・本人の言葉・新しい作品との関係を公式で確かめる。
2. lisani2027.md ＝「LISANI!TOKYO 2027」（正式名は公式で確かめる）R9年 2/20・2/21 TOYOTA ARENA TOKYO（peek.txt の 53435 ほか）。今回の発売＝登録に R9年 1/8 から始まる枠がある（受付名・抽選か先着かを売り場で確かめる）。日ごとの出演者を取り違えない・全員を漏れなく。イベントの趣旨・今年の見どころ・開場開演・料金を公式で確かめる。
3. arimura.md ＝有村竜太朗の全国ツアー「有村竜太朗 TOUR 2026-2027「デも/demo #3」」（正式名は公式で確かめる）〜R9年 3/6（peek.txt の 21410 ほか）。今回の発売＝登録に R9年 1/10 から始まる枠がある（どの会場かを売り場で確かめる）。もう終わった公演をこれからの公演のように書かない。これからの会場を漏れなく・会場ごとの日時と料金。ツアーや作品の趣旨・本人の言葉を公式で確かめる。
''' + s[j:]
s = s.replace('「桜木みなと（読みは確かめる）」「春乃さくら（読みは確かめる）」', '「有村竜太朗（読みは確かめる）」')
wr('brief.md', s)
c = mv(rd(O + 'check.py')).replace("('londonway', 'humbert', 'm1tour')", "('flowercompanyz', 'lisani2027', 'arimura')"); assert "'arimura'" in c; wr('check.py', c)
f = mv(rd(O + 'fc_brief.md')); i = f.index('## 見るもの'); j = f.index('## やり方')
f = f[:i] + r'''## 見るもの
- C:\Users\user\oshinavi\tmp\x1229\art29\flowercompanyz.md（フラワーカンパニーズのツアー・これからの会場ごとの日時・料金・受付の日時と抽選／先着）
- C:\Users\user\oshinavi\tmp\x1229\art29\lisani2027.md（LISANI!TOKYO 2027・R9年 2/20・2/21・日ごとの出演者・開場開演・料金・受付）
- C:\Users\user\oshinavi\tmp\x1229\art29\arimura.md（有村竜太朗のツアー・これからの会場の日程・料金・受付）

''' + f[j:]
f = f.replace('ハンバートハンバートと M-1 ツアーの会場ごとの日程（取り違え・抜け）', '有村竜太朗のツアーの会場ごとの日程とリスアニ!の日ごとの出演者（取り違え・抜け）')
wr('fc_brief.md', f)
raise SystemExit(rd(N + 'peek.txt'))
k = '- 🎬 12/29 1/2 の SNS の文と表紙'; assert t.count(k) == 1
nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace(k, '- 📖 12/29 今日の記事3本＝ASKA（aska2027）・LISANI!TOKYO 2027（lisani2027）・有村竜太朗（arimura）＝tmp/x1229/art29（書き手の係が動作中・10:07 の目覚ましでもう一度出さない）▶ 独立の確かめ（fc_brief.md）→ 直し → 本文を全文チャットへ・確認ページ・PushNotification → すちこの OK → 組みこみ' + nl + k)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print(rd(N + 'peek.txt')[:7000])
