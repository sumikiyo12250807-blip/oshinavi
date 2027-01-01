# -*- coding: utf-8 -*-
# お話・J-POP の案・読みの出典・引き継ぎを書く → 記録（公開はしない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x0102/vid/'
assert '食い違い 0' in io.open(D + 'lyrics0106_check.txt', encoding='utf-8').read()
def w(p, t):
    with io.open(p, 'w', encoding='utf-8') as f: f.write(t)
w(D + 'story0106.md', '''# 1/6 発売のまとめ2本（1/2 朝にチャットへ出した・すちこの OK 待ち）
絵の頼み方は memory feedback_anesan_video_rules の 12/28 の段。漫才・落語の場面はなし。最後にねえさんの声かけ。

## お笑い「空から落ちてきた、片っぽのハイヒール」
人＝ねえさん・ぶんちゃん・ララちゃん・町の人たち・雲の上の大きなねえさん／場所＝朝の大通り（ビルの町）と空／色＝赤・白・金
服＝ねえさんは真っ白なロングコートに赤い手袋と大きな金の耳かざり。雲の上の大きなねえさんは、すそが雲になった赤いドレス
1 朝の大通りに、ビルより大きな赤いハイヒールがどーん 2 みんなで見上げると、かかとが折れている・空から大きなため息 3 雲のすき間に、片足だけはだしで寒そうな大きなねえさん 4 だれも怒らない。町じゅうの人がはしごをかけてくつをみがく
5 ねえさんが赤いリボンでかかとをしっかり結ぶ 6 ぶんちゃんとララちゃんが、中にふわふわの毛布をしいてあたためる 7 大きなねえさんがそっと足を入れる・ぴったり・にっこり 8 お礼に、みんなを手のひらに乗せて雲の上へ。くつの中じきに金の文字で oshinavi.jp
見せ方＝地面から見上げる → くつの上を歩くように近づく → 最後は空から見おろす（大きい小さいの差で見せる）
最初の1秒＝画面いっぱいの赤いハイヒールと、その前に立つ白いコートのねえさん
声かけ＝「あなたの推しは誰？ コメントで教えてね」

## J-POP（お話なし）曲のジャンル＝ブラスの入ったファンク
服＝コバルトブルーとレモンイエローの2色だけ。肩の大きなロングジャケット・太いパンツ・白いブーツ。5人とも形を変える
人と動き＝ボーカル（すその長い黄色のコートをひるがえす）・サックス（体を大きくそらす）・トランペット・ベース（低くかまえる）・ダンサー（拍でぴたっと止まる）
背景＝真っ白なスタジオに、巨大な黄色い丸と青い階段。物は置かない
見せ方＝画面をたて3つに割って、指先・くつ・顔を拍で見せる → サビで1枚につながって5人がそろう。拍でぴたっと止まるたびに雑誌の表紙のように決まる
最初の1秒＝黄色いコートのねえさんのアップ。こちらに手を出してウインク
声かけ＝「登録してね また会いましょ」
どこがおしゃれか＝色を2色にしぼる・大きな形の服・なにもない背景

## 曲の候補（同じ日の2曲で声を分ける・お笑いは男の人の声が続いたので女の人に）
お笑い＝①60年代のゴーゴー（オルガン・手拍子・はりのある女の人）②はずむスウィング（ピアノとウッドベース・低めで色っぽい女の人）
J-POP＝①ブラスのファンク（なめらかで甘い高めの男の人）②アフロビート（太鼓とベース・やわらかい男の人）

前の数本との違い＝1/3 上下に動く竹・1/4 初詣と窓の星・1/5 重箱と雪の夜。今回は雪もお正月も使わない・和の物なし
''')
w(D + 'readings_check0106.md', '''# 1/6 発売の歌詞の読みと発売の確かめ（1/2 朝）
- 尾崎裕哉＝Ozaki Hiroya（https://en.wikipedia.com/wiki/Hiroya_Ozaki ）・林部智史＝はやしべさとし（https://thetv.jp/person/2000009475/ ）・稲場愛香＝いなばまなか（https://thetv.jp/person/2000003913/ ）＝検索結果で見た
- 岡村和義＝おかむらかずよし（公式サイトの住所 okamurakazuyoshi.com のつづり）・林家たい平＝はやしやたいへい（https://thetv.jp/person/0000134549/ を含む検索結果）・松元ヒロ＝まつもとひろ（検索結果）・めぞん吉野＝よしの（吉野おいなり君・検索結果）
- 花いろは・ゼロカラン・ザンゾウ・ダイタク・モグライダーともしげ＝字のまま／金魚番長・EXILE AKIRA・Blueberry Girls＝ふつうの読み（読み仮名の出典は開いていない）
発売時刻＝歌う15組の公演の売り場・公式のページを 1/2 朝に開いて登録と同じ
外した＝桂文五郎（読みの出典が見つからない）・フューチャーサイダー（売り場のページで 1/6 22:30 を読み取れない＝登録 55291 は朝の便で見直す）・NMB48（お笑いの札だがアイドル）・MISAMO（会員の2次先行）ほか
''')
b = open('plan.md', 'rb').read(); nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
L = b.split(nl)
k = [i for i, l in enumerate(L) if '**いまの歌詞＝2027/1/5(火)'.encode() in l]
assert len(k) == 1, k
L[k[0]] = L[k[0]].replace('いまの歌詞＝2027/1/5'.encode(), 'ひとつ前の歌詞＝2027/1/5'.encode(), 1)
L.insert(1, ('- 🎵📌 **いまの歌詞＝2027/1/6(水)発売まとめ2本** tmp/x0102/vid/suno_owarai_0106j.txt・suno_jpop_0106j.txt（作り方 mk_lyrics0106.py・新しい形の1回目）'
  '▶ お笑い「空から落ちてきた、片っぽのハイヒール」8組（10時 めぞん吉野 千葉・金魚番長／ゼロカラン／ザンゾウ 東京・ダイタク 埼玉・モグライダーともしげ 東京／11時 松元ヒロ 東京 先行・林家たい平 福島ほか 先行）'
  '／J-POP（お話なし・ブラスのファンク・青と黄色の2色）7組（11時 尾崎裕哉 北海道・林部智史 山梨・稲場愛香 北海道／12時 岡村和義 埼玉ほか／15時 EXILE AKIRA 東京＝ここまで先行／20時 花いろは 東京／22時 Blueberry Girls 東京）'
  '▶ 登録と突き合わせ 食い違い0・売り場も今朝開いて時刻一致 ▶ 案の全部 story0106.md・読みの出典 readings_check0106.md'
  ' ▶ ❓お話と J-POP の案の OK 待ち → OK のあと 曲（Suno・聞かずに作る・お笑いは女の人／J-POP は男の人）→ 見本の絵1枚ずつ → OK → 残り'
  ' ▶ 📌 朝の便で：55291 フューチャーサイダーの 1/6 22:30 を売り場で見直す（今朝は読み取れなかった）').encode())
open('plan.md', 'wb').write(nl.join(L))
p = '.claude/state/alarms_20270102.txt'
s = io.open(p, encoding='utf-8').read()
h = [l for l in s.split('\n') if '歌詞' in l and ('05:23' in l or '5:23' in l) and '済み' not in l]
if h: w(p, s.replace(h[0], '✅済み ' + h[0], 1))
print('目覚ましの控え', h[:1])
w(D + 'msg_lyr0106.txt', '''1/2 朝（commit だけ）：1/6 発売のまとめ2本の歌詞・お笑いのお話・J-POP の服と動きの案・読みの出典

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE
''')
files = [D + x for x in sorted(os.listdir(D)) if x.endswith(('.py', '.txt', '.json', '.md'))]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_lyr0106.txt', 'plan.md', p] + files, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, (r.stdout + r.stderr)[-500:])
print(subprocess.run(['git', 'log', '--stat', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout[-1500:])
