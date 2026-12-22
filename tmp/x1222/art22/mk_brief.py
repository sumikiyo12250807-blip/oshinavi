# -*- coding: utf-8 -*-
# 12/22 記事3本の頼み書き＝きのう（x1221/art21/brief.md）の写しで、3本の節と置き場だけ今日に。check.py も写す
import io
R = 'C:/Users/user/oshinavi/tmp/'
s = io.open(R + 'x1221/art21/brief.md', encoding='utf-8').read()
i = s.index('## 3本'); j = s.index('- 読み違えそうな')
three = r'''## 3本（出力は C:\Users\user\oshinavi\tmp\x1222\art22\<slug>.md）
1. teranaka.md ＝寺中友将（KEYTALK）の弾き語りツアー「寺中友将弾き語りツアー2027 ～花粉が舞う前に俺が舞う～」（正式名は公式で確かめる）。今回の発売＝12/26(土) 12:00 の一般先着（TIGET・peek.txt の 66877 松山 2/7・66880 岡山 2/8・66883 名古屋 2/18・66885 和歌山 2/19・66888 下北沢 2/23）。公式サイト（KEYTALK の公式・寺中友将の告知・TIGET のページ）でツアー名・会場と日程・開場開演・料金・ドリンク代・席の種類（シッティング）・中身（弾き語りの趣旨・本人の言葉があれば）を確かめる。ほかの会場があれば公式で確かめた分だけ。経歴・メンバーの年譜は書かない。
2. dendo.md ＝中田カウスの「漫才のDENDO in 三越劇場」（正式名は公式で確かめる）R9年 3/18(木)・14:00 の回と 18:30 の回（peek.txt の 69356・69357）。今回の発売＝12/26(土) 10:00 の一般発売（FANY チケット・〜R9年 3/17 23:59）。FANY のページ・よしもとの公式で公演名・出演（中田カウス・タカアンドトシ・もりやすバンバンビガロ・すゑひろがりず・ミキ・レインボー・エバース＝回ごとの違いがあれば確かめる）・開場開演・料金・企画の中身（「漫才のDENDO」が何かを公式の言葉で）を確かめる。経歴・受賞の年譜は書かない。
3. morisakiwin.md ＝MORISAKI WIN（森崎ウィン）の「MORISAKI WIN CLASSICS」（正式名・ツアーかどうかは公式で確かめる）。peek.txt では 62036 東京 タクトホームこもれびGRAFAREホール R9年 3/13・64137 大阪 新歌舞伎座 R9年 4/25・49839 静岡 菊川文化会館アエル R9年 5/22。今回の発売＝12/27(日) 11:00 からの大阪公演の「プレイガイド最速先行」（〜R9年 1/12・64137）＝どの売り場の受付かを売り場か公式で確かめる（OSHINAVI の登録に飛び先の URL が無い）。一般発売 R9年 1/30 10:00 も確かめて短く。公式サイト（森崎ウィンの公式・所属・新歌舞伎座）で公演名・会場と日程・開場開演・料金・中身（クラシックの曲を歌う企画なのか・共演・本人の言葉）を確かめる。2/12 の Zepp Haneda・2月の新宿村LIVE などのツアー、ミュージカルの出演はこの記事に入れない。経歴・出演作の年譜は書かない。
'''
s = s[:i] + three + s[j:]
s = s.replace('12/21 記事3本', '12/22 記事3本').replace('x1221\\art21', 'x1222\\art22')
s = s.replace('「沢田研二（さわだ けんじ）」「竹越かずゆき（たけこし かずゆき）」', '「寺中友将（てらなか ゆうすけ）」「中田カウス（なかた かうす）」')
assert 'x1221' not in s
io.open(R + 'x1222/art22/brief.md', 'w', encoding='utf-8').write(s)
c = io.open(R + 'x1221/art21/check.py', encoding='utf-8').read()
c = c.replace(r'tmp\x1221\art21', r'tmp\x1222\art22').replace("('julie', 'godiego', 'lynch')", "('teranaka', 'dendo', 'morisakiwin')")
assert 'x1221' not in c and 'teranaka' in c
io.open(R + 'x1222/art22/check.py', 'w', encoding='utf-8').write(c)
print('ok', len(s))
