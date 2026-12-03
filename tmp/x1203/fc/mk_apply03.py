# -*- coding: utf-8 -*-
# 12/3 音楽ニュースから見つけたファンクラブ先行（N）を入れる道具を、12/2 の fc_apply02.py から写す
import io, shutil
X = 'C:/Users/user/oshinavi/tmp/'
s = io.open(X + 'x1202/fc/fc_apply02.py', encoding='utf-8').read()
P = [("D = 'tmp/x1202/fc/'", "D = 'tmp/x1203/fc/'"),
     ("lp = 'logs/assigned_2026-12-02.md'", "lp = 'logs/assigned_2026-12-03.md'"),
     ("'## 12/2 ファンクラブ先行（音楽ニュースのツアー発表から公式の公開ページ・別の係の読み直しで一致）%d件'",
      "'## 12/3 ファンクラブ先行（木曜の音楽ニュース＝ナタリー 12/2〜12/3 のツアー発表から公式の公開ページ・別の係の読み直しで一致）%d件'"),
     ("'12/2（commit だけ・夜の push）：ファンクラブ先行 %d件を足した（すちこ「止めないでどんどん取りに行ってね」「音楽情報配信してる記事をチェックするとかもいいかも」）＝音楽ニュース（Billboard JAPAN・BARKS・Real Sound など）の 11/25〜12/2 のツアー発表から、係が公式の公開ページで受付期間を探し、別の係が URL だけで読み直して公演日・会場・受付の始まり/終わりが一致した分（%s）\\n\\n'",
      "'12/3（commit だけ・夜の push）：ファンクラブ先行 %d件を足した（木曜 10:37 の音楽ニュース＝memory project_fc_watchlist_weekly）＝音楽ナタリーの 12/2〜12/3 のツアー発表から、係が公式の公開ページで受付期間を探し、別の係が URL だけで読み直して公演日・会場・受付の始まり/終わりが一致した分（%s）\\n\\n'"),
     ("b'fc_apply02'", "b'fc_apply03'"),
     ("D + 'fc_apply02.py', D + 'inject_fc.py'", "D + 'fc_apply03.py', D + 'inject_fc.py'")]
for a, b in P:
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
io.open(X + 'x1203/fc/fc_apply03.py', 'w', encoding='utf-8').write(s)
shutil.copy(X + 'x1202/fc/inject_fc.py', X + 'x1203/fc/inject_fc.py')
compile(s, 'fc_apply03.py', 'exec')
print('ok')
