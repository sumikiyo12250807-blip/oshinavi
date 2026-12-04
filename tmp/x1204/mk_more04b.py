# -*- coding: utf-8 -*-
# 12/4 20時すぎ すちこ「昨夜はそうでもなかった　今日の朝にいっぱい集めてきてくれた　今夜今朝行ったところにも行ってみて」
#  ＝今朝の other_vendors04.py（松竹・宝塚・チケットボード・ラグビー・チケットペイ・TIGET・Bリーグ＝TIGET 1814件・チケットペイ 80件）を夜通しにも
#  → ov_night04.py（置き場 tmp/x1204/ov_n/・commit の文を夜通しに）を作り、night_more04.py の段を ov_night04 → corich04 に替える
#    （newv04 は今朝の5つと重なるので外す）
import io, os
os.chdir('C:/Users/user/oshinavi')
T = 'tmp/x1204/'
s = io.open(T + 'other_vendors04.py', encoding='utf-8').read()
for a, b in [("D = 'tmp/x1204/ov/'", "D = 'tmp/x1204/ov_n/'"),
             ("b'other_vendors04'", "b'ov_night04'"),
             ("'12/4 朝（commit だけ）：%s の新しい公演を集めて新着へ %d件（番人を通した分だけ・振り分けは番人のあと）＝すちこ「他の売り場も見てきて」",
              "'12/4 夜通し（commit だけ）：%s の新しい公演を集めて新着へ %d件（番人を通した分だけ・振り分けは朝の便）＝すちこ「今夜今朝行ったところにも行ってみて」")]:
    assert a in s, a[:40]
    s = s.replace(a, b)
io.open(T + 'ov_night04.py', 'w', encoding='utf-8').write(s)
m = io.open(T + 'night_more04.py', encoding='utf-8').read()
a = "for f in ('newv04.py', 'corich04.py'):"
assert a in m
m = m.replace(a, "for f in ('ov_night04.py', 'corich04.py'):")
m = m.replace('新しい売り場5つ → CoRich', '今朝の売り場7つ（松竹・宝塚・チケットボード・ラグビー・チケットペイ・TIGET・Bリーグ）→ CoRich')
io.open(T + 'night_more04.py', 'w', encoding='utf-8').write(m)
io.open(T + 'mk_more04b.txt', 'w', encoding='utf-8').write('ok\n')
