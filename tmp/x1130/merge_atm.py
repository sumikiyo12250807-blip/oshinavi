# -*- coding: utf-8 -*-
# 11/30 夜 すちこ「今後同じイベントはまとめる」＝同じ公演の別売り場を聞かずに1枚に
#  BS-TBS Presents「All That Music2027」（R9年 2/2 LINE CUBE SHIBUYA）＝ぴあ 52921 ← e+ 48006（12/4 の動画の流れる字幕で見つけた）
#  ⚠️ ぴあどうしの 56973（まとめページ b2672423）は同じ売り場の重なり＝聞く（お疲れ様）・触らない
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'tmp/x1130/merge_cross_1201.py', encoding='utf-8').read()
s = s.replace("PLAN = [(52343, [53962], '文治', 'ウインクあいち'), (58976, [55729], '貞鏡', '博品館'), (57788, [60343], '多摩2027', 'パルテノン多摩')]",
              "PLAN = [(52921, [48006], 'All That Music', 'SHIBUYA')]")   # e+ の会場名は空白が NBSP（LINE\xa0CUBE\xa0SHIBUYA）
s = s.replace("b'merge_cross_1201'", "b'merge_atm'")
assert "52921" in s and 'merge_atm' in s
exec(compile(s, 'merge_atm', 'exec'))
