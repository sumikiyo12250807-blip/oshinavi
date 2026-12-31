# 今日の記事3本を組みこむ道具を写して作るだけ（動かさない＝すちこの OK のあと）
import io, re
s = io.open('tmp/x1228/art28/publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1228/art28/', 'tmp/x1229/art29/').replace("'tmp/x1228/day'", "'tmp/x1229/art29/publish3.txt'").replace('pickup_1228', 'pickup_1229')
A = """A = [
 ('flowercompanyz2704', 'flowercompanyz', 'フラワーカンパニーズ', 'R9年 4/3(土)〜6/27(日) 全国22公演', '39382,45034,738,24125,40634,40635,49241,68466,71475'),
 ('lisani2027', 'lisani2027', 'LISANI', 'R9年 2/20(土)・2/21(日) 16:00 東京・TOYOTA ARENA TOKYO', '53435'),
 ('arimura2702', 'arimura', '有村竜太朗', 'R9年 2/6(土)〜3/6(土) 全国11公演', '21410'),
]
"""
s, n = re.subn(r"A = \[\n.*?\n\]\n", lambda m: A, s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"'12/28（commit[^\n]*", lambda m: "'12/29（commit・公開は夜の push）：すちこの OK＝記事3本＝フラワーカンパニーズ 38周年ツアー・LISANI！TOKYO 2027・有村竜太朗 TOUR 2026-2027（独立の確かめを通した版）／描画失敗0\\n\\n'", s); assert n == 1
s = s.replace('session_01FQDm48PYyMDuo3e4L16PmC', 'session_01FQDm4A3QKjwD29cH32GgWb')
assert 'x1228' not in s
compile(s, 'p', 'exec'); io.open('tmp/x1229/art29/publish3.py', 'w', encoding='utf-8').write(s); print('ok')
