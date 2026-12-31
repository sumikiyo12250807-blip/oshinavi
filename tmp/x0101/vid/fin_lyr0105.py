# -*- coding: utf-8 -*-
# お話・読みの出典・引き継ぎを書く → 記録（公開はしない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x0101/vid/'
assert '食い違い 0' in io.open(D + 'lyrics0105_check.txt', encoding='utf-8').read()
def w(p, t):
    with io.open(p, 'w', encoding='utf-8') as f: f.write(t)
w(D + 'story0105.md', '''# 1/5 発売のまとめ2本のお話（1/1 朝にチャットへ出した・すちこの OK 待ち）
見本の絵の頼み方は memory feedback_anesan_video_rules の 12/28 の段。漫才・落語の場面はなし。

## お笑い「重箱アパートのお引っ越し」
人＝ねえさん・ぶんちゃん・ララちゃん・黒豆／えび／栗きんとん／伊達巻の住人たち・七草の若い葉っぱたち／場所＝朱と黒の三段の重箱（中がアパートの部屋）
1 三が日が明けた朝、ねえさんが重箱のふたを開ける 2 中は小さなアパート・おせちの住人が荷づくり中 3 黒豆の一家が豆の自転車で出発 4 えびと栗きんとんが階段で荷物を運ぶ
5 みんなで門の前に並んで記念写真 6 手をふってお見送り・部屋がからっぽ 7 いちばん下の段で、ぶんちゃんとララちゃんが伊達巻のふとんで丸くなって寝ている 8 トントンと戸が鳴り、七草の若葉たちがかばんを持って引っ越してくる・表札に oshinavi.jp
見せ方＝重箱を横から切った断面・段ごとにカメラが上から下へおりる

## J-POP・アイドル「名前のない年賀状」
人＝ねえさん・ぶんちゃん・ララちゃん・小さな雪だるま／場所＝雪の夜の町 → 丘の上
1 郵便受けに雪がひとひら・年賀状が1枚 2 名前がない・指でさわると冷たくて少しぬれている 3 雪の上に小さな丸い足あと 4 足あとをたどって夜の町へ 5 街灯が1つずつ公演の名前を照らす
6 丘の上に、ひとりぼっちの小さな雪だるま（手に色えんぴつ＝差出人） 7 ねえさんたちがとなりに雪だるまを作って、みんなで並ぶ 8 夜明けの丘に雪だるまがずらり・新しい年賀状に oshinavi.jp
見せ方＝年賀状が1枚ずつめくれて、次の場面になる

前の数本との違い＝12/28 と 1/2 はお風呂と湯気・1/3 は上下に動く竹・1/4 は初詣と窓の星
''')
w(D + 'readings_check0105.md', '''# 1/5 発売の歌詞の読みと発売の確かめ（1/1 朝）
- 千原兄弟＝ちはらきょうだい（https://thetv.jp/person/0000125768/ ・検索結果で見た）
- 天野なつ＝あまのなつ（Anime News Network の人物ページ id=138008・検索結果で見た）／長谷川萌美＝Hasegawa Moemi（https://up-front.fandom.com/wiki/Hasegawa_Moemi ・ファンの作るページのローマ字・検索結果で見た）
- FES☆TIVE＝ふぇすてぃぶ（UtaTen・検索結果で見た）／MADAME EDWARDA＝マダム・エドワルダ（検索結果のカタカナ表記で見た）
- 博多華丸・大吉・すゑひろがりず＝前に確かめ済みの読み
- チュートリアル・フットボールアワー・ミルクボーイ・バッテリィズ・スキンヘッドカメラ・ハンバートハンバート・カイジューバイミー＝名前の字のまま読んだ／ASKA＝あすか（今回は出典を開いていない）
発売時刻＝歌う15組の公演の売り場・公式のページを 1/1 朝に開いて全部登録と同じ（お笑いは1組につき1公演ずつ）
外した＝NONA REEVES（公式のお知らせで 1/5 18:00 の受付を読み取れなかった＝登録 71705 は朝の便で見直す）・滝音と NMB48（FANY の会員の先行）・めいと・天田優子 ほか（7組にそろえた）
''')
b = open('plan.md', 'rb').read(); nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
L = b.split(nl)
k = [i for i, l in enumerate(L) if '**いまの歌詞＝2027/1/4(月)'.encode() in l]
assert len(k) == 1, k
L[k[0]] = L[k[0]].replace('いまの歌詞＝2027/1/4'.encode(), 'ひとつ前の歌詞＝2027/1/4'.encode(), 1)
L.insert(1, ('- 🎵📌 **いまの歌詞＝2027/1/5(火)発売まとめ2本** tmp/x0101/vid/suno_owarai_0105j.txt・suno_jpop_0105j.txt（作り方 mk_lyrics0105.py）'
  '▶ お笑い「重箱アパートのお引っ越し」8組・全部10時（博多華丸・大吉／千原兄弟／チュートリアル／フットボールアワー 東京・ミルクボーイ／バッテリィズ 大阪ほか・すゑひろがりず 千葉ほか・スキンヘッドカメラ 北海道）'
  '／J-POP・アイドル「名前のない年賀状」7組（10時 ASKA 東京ほか 先行／12時 ハンバートハンバート 北海道 先行／20時 天野なつ 福岡・長谷川萌美 神奈川／21時 カイジューバイミー 福岡／22時 FES☆TIVE 東京／23時 MADAME EDWARDA 東京）'
  '▶ 登録と突き合わせ 食い違い0・売り場のページも今朝開いて発売時刻一致 ▶ 読みの出典 readings_check0105.md'
  '▶ ジャンルの候補＝お笑い カントリー・甘くかすれた男の人／J-POP エレクトロポップ・ささやくような女の人'
  ' ▶ ❓お話2つ（story0105.md）の OK 待ち → OK のあと 曲（Suno・聞かずに作る）→ 見本の絵1枚 → OK → 残り'
  ' ▶ 📌 朝の便で：71705 NONA REEVES の 1/5 18:00 の受付を公式で見直す（今朝は読み取れなかった）').encode())
open('plan.md', 'wb').write(nl.join(L))
p = '.claude/state/alarms_20270101.txt'
s = io.open(p, encoding='utf-8').read(); assert '\n05:23 歌詞' in s
w(p, s.replace('\n05:23 歌詞', '\n✅済み 05:23 歌詞', 1))
w(D + 'msg_lyr0105.txt', '''1/1 朝（commit だけ）：1/5 発売のまとめ2本の歌詞・お話・読みの出典・1/1 の目覚ましの一覧

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
files = [D + x for x in sorted(os.listdir(D)) if x.endswith(('.py', '.txt', '.json', '.md'))]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_lyr0105.txt', 'plan.md', p] + files, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, (r.stdout + r.stderr)[-500:])
print(subprocess.run(['git', 'log', '--stat', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout[-1500:])
