# -*- coding: utf-8 -*-
# 12/25 朝の動画の結果を motion1228.md・plan.md・memory に書き足す（1回だけ）
R = 'C:/Users/user/oshinavi/'
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/'

def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)

p = R + 'tmp/x1224/vid/motion1228.md'
s = rd(p)
if '07:2x 無料の Gemini' not in s:
    s = s.rstrip() + '''

✅ 12/25 06:55〜07:07 お笑いの残りを ChatGPT で9枚描いて全部そろった（xa・xb・xc は2枚の場面・xc の1枚目は元の絵）
✅ 07:18 試し動画＝tmp/video/matome1228o/trial.mp4（70秒・音つき・24コマを目で見た）→ すちこに送った ▶ ❓感想待ち → OK なら `python -X utf8 tmp/video/render1228.py o full`
  新しい見せ方＝湯気で場面が替わる／県を歌うとちょうちんに灯がともる／1場面2〜3枚の重ね替え（最後の場面は笑顔で終わる形に直した）
🆕 07:2x 無料の Gemini（Nano Banana 3）で J-POP の絵＝背景がぴたっと同じまま人だけ動く。✅ s01・s03・s05・s06 は _q・_q3 の2枚ずつ、s08 は _q だけ（計9枚・Downloads/moon_jpop_1228_*・目で見て OK）
⛔ 07:2x 5時間の枠が切れた（10:43 に戻る）＝1回の枠で描けたのは9枚 ▶ 10:46 の目覚ましで続き
▶ 残り＝s08_q3（しゃがんで足もとの星の瓶をなでる・その瓶だけ輝く）→ s02・s04・s07・s09〜s12・xa〜xc の _q・_q3（元の絵の一覧＝oshinavi_private/sheet_p1228.png）
  構図の割り当て（済み）＝s01 右・s03 背中ごし中央・s05 真上から中央・s06 右の全身（ねこ手前左）・s08 引きで小さく中央 ▶ 残りは左・アップ・真横・下から見上げを混ぜる。s11 は窓に小文字 oshinavi.jp
  頼み方＝新しい場面は元の絵を1枚添付（file input）→ 入力欄をクリック → 文 → Return。2コマ目は添付なしで「いまの絵と同じ場面の2秒後…カメラの位置と背景は1ミリも動かさず」
  保存＝チャットの最後の絵（model-response の中の幅600より大きい img）。前の絵の src と違うのを確かめてから。blob の fetch が失敗したら canvas に描いて png にする
'''
    wr(p, s)

p = R + 'plan.md'
s = rd(p)
a = '- 🎬 02:3x 12/28 お笑いの絵'
assert s.count(a) == 1
nl = '\r\n' if '\r\n' in s else '\n'
if '07:18 12/28 お笑いの試し動画' not in s:
    s = s.replace(a, '- 🎬 ✅07:18 12/28 お笑いの試し動画を送った（❓感想待ち → OK なら render1228.py o full）▶ J-POP の絵は無料の Gemini で9枚・枠は 10:43 に戻る → 10:46 の目覚ましで続き（残りと頼み方＝motion1228.md のいちばん下）▶ チャッピーは週の枠の残り約1割（12/27 の昼ごろ戻る）' + nl + a)
    wr(p, s)

wr(M + 'reference_gemini_free_images.md', '''---
name: reference-gemini-free-images
description: 動画の絵は無料の Gemini（gemini.google.com・すちこのログイン済み）でも描ける＝2コマ目の背景がぴたっと同じ。1回の枠で9枚ほど・5時間で戻る。チャッピーと両方使い
metadata:
  type: reference
---

12/25 朝、すちこ「チャッピー使えないわね　Geminiに乗り換えようかしら」→ 無料の Gemini で試したら、2コマ目（同じ場面の2秒後）の背景が動かず、人とねこだけ動く。チャッピーより動きのコマに向いている。

- 枠（画面で見た数字）：無料は 5時間の枠で実際に9枚。週の枠もある。設定の「使用状況」に残りと戻る時刻が出る。公式ページに画像の枚数は書いていない
- チャッピー（Plus）も 5時間の枠と週の枠の2段。週の枠が先に減る（12/25 朝で残り約1割・12/27 の昼ごろ戻る）
- 有料：AI Plus 月725円＝上限2倍／AI Pro 月2,900円＝4倍（公式・12/25 に見た）。「アップグレード」は押さない＝お金はすちこが決める
- 使い方と保存のしかたの正＝tmp/x1224/vid/motion1228.md の 12/25 07:2x の段

**Why:** 絵の枠が足りなくて動画が遅れるのが、すちこのいちばんの不満だった。
**How to apply:** 毎日のまとめ動画は、チャッピーと Gemini の両方の枠を使う。動きのコマは Gemini を先に。1本の動画の中では絵の道具を混ぜない（絵柄がそろう）。本業のポスターのために枠を取っておく必要はない（すちこ「本業ではほとんど使ってない」）。[[feedback_chappy_watch_dont_wait_alarm]]
''')
p = M + 'MEMORY.md'
s = rd(p)
if 'reference_gemini_free_images.md' not in s:
    a = '> 🎬🚨🆕 [OK のあとは待たず' if '> 🎬🚨🆕 [OK のあとは待たず' in s else '🎬🚨🆕 [OK のあとは待たず'
    assert s.count(a) == 1
    nl = '\r\n' if '\r\n' in s else '\n'
    s = s.replace(a, '🎬🆕 [動画の絵は無料の Gemini でも描ける＝動きのコマの背景がずれない・1回の枠で約9枚・5時間で戻る](reference_gemini_free_images.md)' + nl + a)
    wr(p, s)
print('ok')
