# -*- coding: utf-8 -*-
# x1209/art09/publish3.py を 12/11 の3本用に写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1209/art09/publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1209/art09/', 'tmp/x1211/art11/').replace("b'pickup_1209'", "b'pickup_1211'")
a = s.index('A = [\n'); b = s.index(']\n', a) + 2
s = s[:a] + '''A = [
 ('aikawa', '相川七瀬', 'R9年 2/27(土) 16:30 奈良・なら100年会館 大ホール', '45414,57156,59070'),
 ('backhorn', 'THE BACK HORN', 'R9年 2/20(土) 18:00 愛知・ダイアモンドホール', '55315'),
 ('shota', '春風亭昇太', 'R9年 3/13(土) 13:30 富山・新川文化ホール 大ホール', '45460'),
]
''' + s[b:]
MSG = ('12/11 昼（commit だけ・夜の push で公開）：すちこ「聞いたわ　OK」＝記事3本＝pickup/a/aikawa.html（相川七瀬 LIVE 2027 Rock N Roll Journey in 奈良 R9年 2/27・一般 12/12 10:00）・'
       'backhorn.html（THE BACK HORN マニアックヘブンVol.18 名古屋 R9年 2/20・一般 12/12 10:00）・shota.html（春風亭昇太・桂宮治二人会 富山 R9年 3/13・一般 12/14 10:00）＝独立FC 🔴0🟠6🟡6 を直した版')
a = s.index("        '12/9 昼（commit だけ"); b = s.index("\\n'\n", a)
s = s[:a] + "        '" + MSG + s[b:]
s = s.replace('# 12/9 昼 すちこ「3本記事OK」＝記事3本（見取り図寄席・読響 高崎・歌心りえ）', '# 12/11 昼 すちこ「聞いたわ　OK」＝記事3本（相川七瀬・THE BACK HORN・昇太×宮治）')
assert 'x1209' not in s and 'aikawa' in s and '12/9 昼' not in s and 'mitorizu' not in s
io.open('C:/Users/user/oshinavi/tmp/x1211/art11/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
