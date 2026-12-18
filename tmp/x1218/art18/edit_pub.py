# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/tmp/x1218/art18/publish3.py'
s = io.open(p, encoding='utf-8').read()
a = s.index('A = [\n'); b = s.index(']\n', a) + 2
NEW = '''A = [
 ('kaz2027', 'KAZ', 'R9年 2/19(金) 18:30 千葉・千葉県文化会館 大ホール ／ 2/28(日) 17:00 大阪・グランキューブ大阪 メインホール ほか', '26813,29217,33540'),
 ('fukuoka2702', '福岡よしもとお笑いライブ', 'R9年 2/6(土)〜2/28(日) 11:30・13:40・15:50 福岡・よしもと福岡 大和証券劇場', '66118,66119,66120,66121,66122,66123,66125,66126,66127,66128,66129,66130,66131,66132,66133,66134,66135,66136,66137,66138,66139,66140,66141,66142,66144,66145,66146,66150,66151,66152'),
 ('score2027', 'SCORE!!', 'R9年 1/9(土)〜1/15(金) 東京・日本青年館ホール', '55430,57639,58993,65399'),
]
'''
s = s[:a] + NEW + s[b:]
s = s.replace("# 12/17 すちこ「3本OK」＝記事3本（杉山清貴・HEESEY・将棋界の一番長い日）", "# 12/18 すちこ「OK」＝記事3本（KAZ・福岡よしもとお笑いライブ・SCORE!!）")
old = s[s.index("        '12/17（commit だけ"):s.index("        '→ 台帳")]
s = s.replace(old, "        '12/18（commit だけ・昼の push で公開）：すちこ「OK」＝記事3本＝pickup/a/kaz2027.html（KAZ LIVE TOUR 2027・一般 12/19 10:00）・fukuoka2702.html（福岡よしもとお笑いライブ R9年2月の回・一般 12/20 10:00）・score2027.html（SCORE!! ～Musical friends～ 2027・一般 12/19 10:00）＝独立FC 🔴0🟠4🟡5 を見て直した版\\n'\n")
s = s.replace('session_01FQDm4CZkkEtgxyNX1PUCG3', 'session_01FQDm49eKknHJVHZ1UVTePV').replace("b'pickup_1218'", "b'pickup_1218b'")
assert 'kaz2027' in s and 'sugiyama' not in s and '12/17' not in s
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
