# -*- coding: utf-8 -*-
# 12/9 の TikTok＋YouTube の文のページ＝12/7・12/8 の道具（tmp/x1204/vid/mk_sns_page1207.py）を写す
#  🆕12/5 の「今日試すこと」＝YouTube の説明文だけ、2行目に oshinavi.jp の行を上げる（GA4 の YouTube からの来訪を 12/16 に見る）
import io, subprocess, sys
X = 'C:/Users/user/oshinavi/tmp/x1205/vid/'
p = io.open('C:/Users/user/oshinavi/tmp/x1204/vid/mk_sns_page1207.py', encoding='utf-8').read()
for a, b in (("X = 'C:/Users/user/oshinavi/tmp/x1204/vid/'", "X = '%s'" % X),
             ("'tiktok_1207_1208.txt'", "'tiktok_1209.txt'"), ("'sns_note1207.txt'", "'sns_note1209.txt'"),
             ("'sns_1207_1208.html'", "'sns_1209.html'"), ('<title>12/7・12/8 SNS の文</title>', '<title>12/9 SNS の文</title>'),
             ('<h1>12/7・12/8 発売のまとめ4本', '<h1>12/9 発売のまとめ2本'),
             ("    ytd = desc\n", "    _ls = desc.split('\\n'); _k = [j for j, l in enumerate(_ls) if 'oshinavi.jp' in l][0]\n    ytd = '\\n'.join([_ls[0], _ls.pop(_k)] + _ls[1:]) if _k > 1 else desc\n"),
             ("'YouTube 説明文（TikTok と同じ）'", "'YouTube 説明文（2行目に oshinavi.jp を上げた版）'")):
    assert a in p, a
    p = p.replace(a, b)
io.open(X + 'mk_sns_page1209.py', 'w', encoding='utf-8').write(p)
io.open(X + 'sns_note1209.txt', 'w', encoding='utf-8').write('12/9 発売のまとめ2本の文よ。名前・時刻・件数は登録（index.html）から数え直した行と同じにしたわ。YouTube の説明文だけ、今日の試し（2行目に oshinavi.jp）を入れてあるの。\n')
r = subprocess.run([sys.executable, X + 'mk_sns_page1209.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-800:])
