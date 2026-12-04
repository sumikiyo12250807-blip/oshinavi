# -*- coding: utf-8 -*-
# 12/2 の fc_apply02.py を 12/4 夜の見回り用に写す（置き場所・入力ファイル名・記録・説明文だけ替える）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1202/fc/fc_apply02.py', encoding='utf-8').read()
R = [
    ("D = 'tmp/x1202/fc/'", "D = 'tmp/x1204/fc/'"),
    ("A = json.load(io.open(D + '%s.json' % tag, encoding='utf-8'))", "A = json.load(io.open(D + 'found_%s.json' % tag, encoding='utf-8'))"),
    ("[sys.executable, D + 'inject_fc.py', D + 'ok_%s.json' % tag, '--apply']", "[sys.executable, 'tmp/x1202/fc/inject_fc.py', D + 'ok_%s.json' % tag, '--apply']"),
    ("b'fc_apply02'", "b'fc_apply04'"),
    ("lp = 'logs/assigned_2026-12-02.md'", "lp = 'logs/assigned_2026-12-04.md'"),
    ("'## 12/2 ファンクラブ先行（音楽ニュースのツアー発表から公式の公開ページ・別の係の読み直しで一致）%d件'", "'## 12/4 夜 ファンクラブ先行（見回り表の組を公式の公開ページで・別の係の読み直しで一致）%d件'"),
    ("'12/2（commit だけ・夜の push）：ファンクラブ先行 %d件を足した（すちこ「止めないでどんどん取りに行ってね」「音楽情報配信してる記事をチェックするとかもいいかも」）＝音楽ニュース（Billboard JAPAN・BARKS・Real Sound など）の 11/25〜12/2 のツアー発表から、係が公式の公開ページで受付期間を探し、別の係が URL だけで読み直して公演日・会場・受付の始まり/終わりが一致した分（%s）\\n\\n'",
     "'12/4 夜（commit だけ・朝の push）：ファンクラブ先行 %d件を足した（すちこ「今夜ファンクラブの見回りも」）＝見回り表の組を係2人が公式の公開ページで当たり、別の係が URL だけで読み直して公演日・会場・受付の始まり/終わりが一致した分（%s）\\n\\n'"),
    ("session_01FQDm48dAXPgAGoNjRP5MVi", "session_01FQDm4CY8WnxaZo79rz8ENW"),
    ("D + '%s.json' % tag, D + 'verify_%s.json' % tag", "D + 'found_%s.json' % tag, D + 'verify_%s.json' % tag"),
    ("D + 'fc_apply02.py', D + 'inject_fc.py'", "D + 'fc_apply04.py', D + 'mk_apply04.py'"),
]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open('C:/Users/user/oshinavi/tmp/x1204/fc/fc_apply04.py', 'w', encoding='utf-8').write(s)
print('ok')
