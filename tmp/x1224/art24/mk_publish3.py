# -*- coding: utf-8 -*-
# 12/24 すちこ「3本の記事おっけーよ」＝記事3本（浅井健一 SEA SIDE DUCK 大阪・長崎／天津ロード／金属バット 声流電刹ライブ2027）＝x1223 の publish3.py を写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1223/art23/publish3.py', encoding='utf-8').read()
a = s.index('A = [')
b = s.index(']\n', a) + 2
A = ("A = [\n"
     " ('asaikenichi2702', 'asaikenichi', '浅井健一', 'R9年 2/20(土) 15:30 ／ 18:30 大阪・ビルボードライブ大阪 ／ 2/23(火・祝) 17:00 長崎・THE CLUB NAGASAKI', '39383,59895,59896'),\n"
     " ('tenshin2703', 'tenshin', '天津ロード', 'R9年 3/21(日・祝) 14:30 岩手・盛岡劇場 メインホール', '70149'),\n"
     " ('kinzokubat2703', 'kinzokubat', '金属バットの声流電刹', 'R9年 3/8(月) 19:30 大阪・COOL JAPAN PARK OSAKA TTホール', '69355'),\n"
     "]\n")
s = s[:a] + A + s[b:]
s = s.replace("D0 = 'tmp/x1223/art23/'", "D0 = 'tmp/x1224/art24/'").replace("'pickup_1223'", "'pickup_1224'").replace("'tmp/x1223/day'", "'tmp/x1224/day'")
i = s.index("        '12/23（commit")
j = s.index("        'Co-Authored-By")
s = s[:i] + ("        '12/24（commit・昼の push で公開）：すちこ「3本の記事おっけーよ」＝記事3本＝pickup/a/asaikenichi2702.html（浅井健一 ACOUSTIC & ELECTRICーSEA SIDE DUCKー2027 大阪・長崎 先着一般 12/25）・tenshin2703.html（天津ロード〜ちょうど6年前に〜 一般 12/27 10:00）・kinzokubat2703.html（金属バットの声流電刹ライブ2027 一般 12/29 10:00）＝独立FC 🔴0🟠7 を直した版\\n'\n"
             "        '→ 台帳・pickup_list --apply・CD/宿ボタン・カードの記事ボタン／描画失敗0\\n\\n'\n") + s[j:]
s = s.replace('12/23 すちこ「おｋ」', '12/24 すちこ「3本の記事おっけーよ」')
assert 'x1223' not in s and 'fukuyamaaoi' not in s, [l for l in s.splitlines() if 'x1223' in l or 'fukuyama' in l]
io.open('C:/Users/user/oshinavi/tmp/x1224/art24/publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
