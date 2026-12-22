# -*- coding: utf-8 -*-
# 12/26 の SNS ページの道具と表紙の道具を 12/25 から写す（sns_page1226.py・pub_sns1226.py・thumb1226.py）
import io
S = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
X = 'C:/Users/user/oshinavi/tmp/x1222/vid/'
s = io.open(S + 'sns_page1225.py', encoding='utf-8').read()
s = s.replace('tmp/x1221/vid/', 'tmp/x1222/vid/').replace('sns_1225', 'sns_1226').replace('sns_note1225', 'sns_note1226').replace('12/25', '12/26')
io.open(X + 'sns_page1226.py', 'w', encoding='utf-8').write(s)
p = io.open(S + 'pub_sns1225.py', encoding='utf-8').read()
p = p.replace('tmp/x1221/vid/', 'tmp/x1222/vid/').replace('sns_1225', 'sns_1226').replace('sns1225pub', 'sns1226pub')
p = p.replace('12月25日発売', '12月26日発売').replace("'12/25' in s", "'12/26' in s").replace("'12/24' not in s", "'12/25' not in s")
io.open(X + 'pub_sns1226.py', 'w', encoding='utf-8').write(p)
io.open(X + 'sns_note1226.txt', 'w', encoding='utf-8').write(
    '動画はできあがり（すちこ「動画いい感じね」12/22）。名前・時刻は発売の一覧（rows1226）と歌詞の行だけ。曲：お笑い＝スウィングのビッグバンド（1分30秒）・J-POP＝80年代ふうのシティポップ（1分51秒）。ねこはすちこの家のぶんちゃん（キジ白）とララちゃん（三毛）。動画と表紙は Downloads の oshinavi_1226_…。')
t = io.open(S + 'thumb1225.py', encoding='utf-8').read()
a = t.index('CFG = [')
b = t.index(']\ndef gtext')
cfg = '''CFG = [
    dict(k='owarai', pic=DL + 'clean_owarai_1226_%s.png' % OP, l1='12/26(土) 発売', l2='お笑い', l3='朝10時・11時の先行ほか', l4='お城の屋根を ぱくっ！',
         names=['かが屋', 'エバース', '中田カウス', 'ナイツ'],
         STROKE=(40, 24, 20), GLOW=(120, 190, 220), HL=(255, 200, 110), CHIP=(60, 130, 160)),
    dict(k='jpop', pic=DL + 'ball_jpop_1226_%s.png' % JP, l1='12/26(土) 発売', l2='J-POP', l3='朝10時・11時の先行ほか', l4='福引の金の玉で 日本ひとっ飛び！',
         names=['Chage', 'KANA-BOON', '三浦大知', 'きゃりーぱみゅぱみゅ'],
         STROKE=(18, 26, 58), GLOW=(200, 60, 50), HL=(255, 214, 120), CHIP=(170, 40, 40)),
'''
t = t[:a] + cfg + t[b:]
t = t.replace("OP = sys.argv[1] if len(sys.argv) > 1 else 's03'", "OP = sys.argv[1] if len(sys.argv) > 1 else 's09'")
t = t.replace("JP = sys.argv[2] if len(sys.argv) > 2 else 's04'", "JP = sys.argv[2] if len(sys.argv) > 2 else 's03'")
t = t.replace('oshinavi_1225_%s_thumb', 'oshinavi_1226_%s_thumb')
t = t.replace('C:/Users/user/AppData/Local/Temp/claude/s/357093093519/scratchpad/thumb_1225.jpg', 'C:/Users/user/AppData/Local/Temp/claude/s/344559019972/scratchpad/thumb_1226.jpg')
t = t.replace('# 12/25 まとめ2本の表紙', '# 12/26 まとめ2本の表紙（お笑い＝s09 ぱくっ／J-POP＝s03 金の玉で空へ）')
assert "else 's09'" in t and "else 's03'" in t and '1226_%s_thumb' in t and 'thumb_1226.jpg' in t and '1225' not in t.split('CFG')[1]
io.open(X + 'thumb1226.py', 'w', encoding='utf-8').write(t)
for f in (X + 'sns_page1226.py', X + 'pub_sns1226.py'):
    u = io.open(f, encoding='utf-8').read()
    assert 'x1221' not in u and '1225' not in u, (f, [l for l in u.splitlines() if 'x1221' in l or '1225' in l][:5])
print('ok')
