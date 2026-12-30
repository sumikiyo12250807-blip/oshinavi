# -*- coding: utf-8 -*-
# お話・読みの出典・予定表を書く → 記録（公開はしない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1231/vid/'
assert '食い違い 0' in io.open(D + 'lyrics0104_check.txt', encoding='utf-8').read()
def w(p, t):
    with io.open(p, 'w', encoding='utf-8') as f: f.write(t)
w(D + 'story0104.md', '''# 1/4 発売のまとめ2本のお話（12/31 朝にチャットへ出した・すちこの OK 待ち）
見本の絵の頼み方は memory feedback_anesan_video_rules の 12/28 の段。漫才・落語の場面はなし。

## お笑い「止まらないだるまさん」
人＝ねえさん（赤と金の着物・たすきがけ）・ぶんちゃん・ララちゃん・大きなだるまさん／場所＝坂の上の神社 → 坂の町 → 坂の下の広場
1 坂の上でだるまさんがころんと転ぶ 2 転がりだして止まらない・ねえさんが追いかける 3 商店街を通りぬける・のれんに公演の名前 4 橋の上でぽーんとはねる 5 だるまさんの上でねえさんが玉乗り
6 坂の下で、ぶんちゃんとララちゃんが座ぶとんをかかえて待つ 7 ぽふっと着地・みんなで大笑い 8 だるまさんのおなかに oshinavi.jp
見せ方＝町を真上から見たすごろくの道を、だるまさんが転がっていく

## J-POP・アイドル「窓にかいた星」
人＝ねえさん（夜空の紺のドレス・星の髪かざり）・ぶんちゃん・ララちゃん・小さな星たち／場所＝雪の夜の部屋の窓べ
1 こおった窓に指で星をかく 2 線がぴかっと光る 3 本物の星が空からおりてくる 4 窓をあけると星が部屋に入ってくる 5 星が1つずつ公演の名前を照らす
6 ぶんちゃんのしっぽに星・ララちゃんは星を追いかける 7 みんなで歌うと窓の氷がきらきら鳴る 8 朝の窓に oshinavi.jp の文字
見せ方＝くもった窓に指で線をかくと、その線から色がついて絵になる

前の2〜3本との違い＝1/2 は横に流れる絵巻と湯気・1/3 は上下に動く竹と飛び出す絵本
''')
w(D + 'readings_check0104.md', '''# 1/4 発売の歌詞の読みと発売の確かめ（12/31 朝）
- 寺田寛明＝てらだひろあき（https://thetv.jp/person/2090004020/ ）／河口恭吾＝かわぐちきょうご（https://thetv.jp/person/0000138570/ ）／Arakezuri＝アラケズリ（e+ の公演ページのお気に入りワード）
- 武部聡志＝Takebe Satoshi（英語版 Wikipedia・検索結果で見た）／ØMI＝オミ（https://realsound.jp/2021/05/post-757567.html ・検索結果で見た）／Luce Twinkle Wink☆＝るーちぇとぅいんくるうぃんく（UtaTen・検索結果で見た）
- 春とヒコーキ 土岡＝つちおか（https://pedia.3rd-in.co.jp/wiki/春とヒコーキ ＝みんなで書く形のページ・事務所のページではまだ見ていない）
- サノライブ・ストレッチーズ・インテイク・サツマカワRPG・アイマイ！・タイトル未定＝名前の字のまま読んだ（読みがなの載ったページは見つけていない）
発売時刻＝歌う公演の売り場のページを 12/31 朝に開いて全部登録と同じ
外した＝群青団地・惹女香花・十九人（読みの出典が見つからない）・7m!n・うに*・Melodys High ほか（7組にそろえた）
''')
b = open('plan.md', 'rb').read(); nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
L = b.split(nl)
k = [i for i, l in enumerate(L) if l.startswith('- 🎵📌 **いまの歌詞＝2027/1/3(日)'.encode())]
assert len(k) == 1, k
L[k[0]] = L[k[0]].replace('いまの歌詞＝2027/1/3'.encode(), 'ひとつ前の歌詞＝2027/1/3'.encode(), 1)
L.insert(1, ('- 🎵📌 **いまの歌詞＝2027/1/4(月)発売まとめ2本** tmp/x1231/vid/suno_owarai_0104j.txt・suno_jpop_0104j.txt（作り方 mk_lyrics0104.py）'
  '▶ お笑い「止まらないだるまさん」6組・全部東京（22時＝サノライブ・春とヒコーキ 土岡／22時10分＝サツマカワRPG・ストレッチーズ／22時20分＝インテイク・寺田寛明）'
  '／J-POP・アイドル「窓にかいた星」7組（10時 武部聡志 北海道 先行・河口恭吾 大阪／15時 ØMI 愛知ほか 先行／18時 Luce Twinkle Wink☆ 東京／20時 Arakezuri 東京／21時 タイトル未定 北海道／22時 アイマイ！ 東京）'
  '▶ 登録と突き合わせ 食い違い0・売り場のページも今朝開いて発売時刻一致 ▶ 読みの出典 readings_check0104.md'
  '▶ ジャンルの候補＝お笑い スカ・低くてつやのある男の人／J-POP シティポップ・透明感のある女の人'
  ' ▶ ❓お話2つ（story0104.md）の OK 待ち → OK のあと 曲（Suno・聞かずに作る）→ 見本の絵1枚 → OK → 残り').encode())
open('plan.md', 'wb').write(nl.join(L))
w(D + 'msg_lyr0104.txt', '''12/31 朝（commit だけ）：1/4 発売のまとめ2本の歌詞・お話・読みの出典・予定表

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
files = [D + x for x in sorted(os.listdir(D)) if x.endswith(('.py', '.txt', '.json', '.md'))]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_lyr0104.txt', 'plan.md', '.claude/state/alarms_20261231.txt', 'tmp/x1230/mk0104a.py'] + files, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, (r.stdout + r.stderr)[-800:])
