# -*- coding: utf-8 -*-
# 小鳥→ちょうちょ に替えて組み直し・お話・読みの出典・予定表を書く → 記録（公開はしない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1230/vid/'
f = D + 'mk_lyrics0103.py'
s = io.open(f, encoding='utf-8').read()
if 'ことりに' in s: io.open(f, 'w', encoding='utf-8').write(s.replace('ことりに', 'ちょうちょに'))
p = subprocess.run([sys.executable, '-X', 'utf8', f], capture_output=True, text=True, encoding='utf-8')
assert '食い違い 0' in io.open(D + 'lyrics0103_check.txt', encoding='utf-8').read() and 'ちょうちょに' in io.open(D + 'suno_jpop_0103j.txt', encoding='utf-8').read(), p.stderr
io.open(D + 'story0103.md', 'w', encoding='utf-8').write('''# 1/3 発売のまとめ2本のお話（12/30 朝にチャットへ出した・すちこの OK 待ち）
見本の絵の頼み方は memory feedback_anesan_video_rules の 12/28 の段。漫才・落語の場面はなし。

## お笑い「月までのびた門松」
人＝ねえさん（若草色の着物・髪に梅の花）・ぶんちゃん・ララちゃん・月のうさぎ／場所＝お正月の玄関 → 町の上の空 → お月さま
1 玄関の門松に水をやる 2 竹がぐんぐんのびて、ねえさんがつかまったまま空へ 3 屋根・雲・飛行機を追いこす・竹の節に公演の名前 4 お月さまに着くと、うさぎがおもちをごちそうしてくれる
5 竹がしなって、大きなすべり台になる 6 ぶんちゃんとララちゃんが先頭ですべり下りる 7 ねえさんもおもちを持ったまますべる 8 玄関にすとん・門松は元の大きさ・竹に oshinavi.jp
見せ方＝画面がずっと上へのぼっていき、後半はいっきに下へすべり下りる

## J-POP・アイドル「春の国へ飛んだ羽根」
人＝ねえさん（菜の花色の晴れ着・大きなリボン）・ぶんちゃん・ララちゃん・羽根のちょうちょ／場所＝雪の庭 → 一面の菜の花畑
1 雪の庭で羽根つき 2 打った羽根がちょうちょになる 3 追いかけて垣根のすき間をくぐる 4 向こうは春の国・菜の花畑 5 菜の花がゆれて歌う・花びらに公演の名前
6 ぶんちゃんは花にうもれて・ララちゃんの鼻にちょうちょ 7 ねえさんもまん中で歌う 8 雪の庭にもどると、雪の上に菜の花が1輪・羽子板に oshinavi.jp
見せ方＝飛び出す絵本。ページをめくるたびに次の場面が立ち上がる

前の3本との違い＝1/2 は横に流れる絵巻と湯気の場面替え
''')
io.open(D + 'readings_check0103.md', 'w', encoding='utf-8').write('''# 1/3 発売の歌詞の読みと発売の確かめ（12/30 朝）
- 桂惣兵衛＝かつら そうべえ（米朝事務所の経歴の資料 https://www.beicho.co.jp/wp2025/wp/wp-content/uploads/2024/08/9f9569c6397afd396a8b254d9ffeb77f.pdf ・検索結果で見た）🚨e+ のお気に入りワードは「カツラソウベイ」＝事務所のほうを取った
- 桂吉弥＝カツラキチヤ（e+ の公演ページ）／浅倉大介＝あさくらだいすけ（https://thetv.jp/person/0000138921/ ）／SUPER☆GiRLS＝すーぱーがーるず（https://mdpr.jp/model/detail/1886 ）
- 金星☆ジュリエッタ＝きんせいじゅりえった（https://ja.wikid.org/ の項目・検索結果で見た）
- 島田珠代・キンタロー。・NMB48・ギミック＝前からの控え（readings.json）／ミライビト・あぁ～しらき・ワタナベフラワー・けいたろう＝かな書きの名前をそのまま
発売時刻＝歌う公演の売り場のページを 12/30 朝に開いて全部登録と同じ（NMB48 は4公演とも 10:00）
外した＝New Crown（読みの出典が見つからない）・Motto Conte（読みが2通りある）・NMB48 のお笑いの札（アイドルの歌に入れた）
''')
b = open('plan.md', 'rb').read(); nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
L = b.split(nl)
old = '- 🎵📌 **いまの歌詞＝2027/1/2(土)発売まとめ2本**'.encode()
k = [i for i, l in enumerate(L) if l.startswith(old)]
assert len(k) == 1, k
L[k[0]] = L[k[0]].replace('いまの歌詞＝2027/1/2'.encode(), 'ひとつ前の歌詞＝2027/1/2'.encode(), 1)
L.insert(2, ('- 🎵📌 **いまの歌詞＝2027/1/3(日)発売まとめ2本** tmp/x1230/vid/suno_owarai_0103j.txt・suno_jpop_0103j.txt（作り方 mk_lyrics0103.py）'
  '▶ お笑い「月までのびた門松」6組（0時＝桂惣兵衛 福岡・桂吉弥 福岡・ミライビト 東京／10時＝島田珠代・あぁ～しらき・キンタロー。東京）'
  '／J-POP・アイドル「春の国へ飛んだ羽根」7組（10時 NMB48 大阪／18時 SUPER☆GiRLS 東京・ワタナベフラワー 大阪／19時 浅倉大介 東京／20時 けいたろう 東京ほか 先行／21時 金星☆ジュリエッタ 愛知／22時半 ギミック 東京）'
  '▶ 登録と突き合わせ 食い違い0（lyrics0103_check.txt）・売り場のページも今朝開いて発売時刻一致 ▶ 読みの出典 readings_check0103.md'
  '▶ ジャンルの候補＝お笑い ビッグバンドのスウィング・男の人／J-POP ボサノバ・女の人'
  ' ▶ ❓お話2つ（story0103.md）の OK 待ち → OK のあと 曲（Suno・聞かずに作る）→ 見本の絵1枚 → OK → 残り ▶ 浅倉大介 73189・73195 の空の県に東京を入れた（会場 音倉＝世田谷区北沢）').encode())
open('plan.md', 'wb').write(nl.join(L))
io.open(D + 'msg_lyr0103.txt', 'w', encoding='utf-8').write('''12/30 朝（commit だけ）：1/3 発売のまとめ2本の歌詞・お話・読みの出典・予定表／73189・73195 浅倉大介の空の県に東京

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
files = [D + x for x in sorted(os.listdir(D)) if x.endswith(('.py', '.txt', '.json', '.md'))]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', D + 'msg_lyr0103.txt', 'index.html', 'plan.md', '.claude/state/alarms_20261230.txt'] + files, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, (r.stdout + r.stderr)[-800:])
print(io.open(D + 'suno_jpop_0103j.txt', encoding='utf-8').read()[:120])
