# 別の係の確かめを受けて X 3本を直す → 確認ページと指紋を作り直す（動画は作り直さない）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
X = 'tmp/x1231/x/'
R = {'mat01': [
    ('RIKUJOファンクラブの有料会員が買える先行で、', '2027年のRIKUJOファンクラブの有料会員が買える先行で、'),
    ('会員じゃない人の先行は、1/5(火)の朝10時にチケットぴあの抽選、1/9(土)の朝10時に一般の受付が始まる予定なの。', '有料会員じゃない人の先行は、1/9(土)の朝10時から始まる予定なの。'),
    ('10:00 有明ガーデン 新春300本引き／東京（整理券）\n', '10:00 浜田雅功展「空を横切る飛行雲」in 大阪／大阪\n10:00 有明ガーデン 新春300本引き／東京（整理券）\n'),
    ('（下の3つは、発売時刻の案内がまだないの）', '（下の3つは、発売時刻がまだ分かっていないの）'),
    ('有明ガーデンのもちつきは、', '浜田雅功展は、7/10(土)から8/29(日)まで、なんばスカイオの7階よ。\n有明ガーデンのもちつきは、'),
    ('参加は無料で、元日の当日枠は14:00からの回だわ。', '参加は無料で、元日の当日枠は14:00からの回、お昼12時からネットの予約が先着順だわ。'),
    ('10:00 花園近鉄ライナーズ', '10:00 宝塚歌劇 星組『I am Heathcliff』／東京（一般前売）\n10:00 花園近鉄ライナーズ'),
    ('#陸上 ', '#陸上 #浜田雅功展 #宝塚歌劇 ')],
 'mat02': [
    ('明日発売のお笑いのまとめよ。\n', ''),
    ('春休みの時期は、朝10時から始まる日が多いの。', '3/13(土)からは毎日、朝10時の回があるの。'),
    ('BSよしもとの新喜劇は収録もある公演で、', 'BSよしもとの新喜劇は、2/27(土)と2/28(日)の公演で、収録もあるの。\n'),
    ('【1/2(土)発売】\n', '【1/2(土)発売】\n00:00 イチバンボシ エル・カブキ／高田ぽる子／トワイライト渚 ほか／東京（予約）\n'),
    ('00:00 桂惣兵衛 独演会／福岡（当日券の価格）\n', '00:00 桂惣兵衛 独演会／福岡（当日券の価格）\n00:00 Motto Conte 相性はいいよね／エビカレンダー ほか／東京（予約）\n00:00 ミライビト ギぎギ／長い群青 ほか／東京（予約）\n')],
 'mat03': [
    ('明日発売のフェスとアイドル、J-POPのまとめよ。\n', ''),
    ('お昼12時にファンクラブ先行の受付が始まるの。', 'お昼12時に抽選の先行が始まるの。\nファンクラブの会員も、会員じゃない人も、受付は1/12(火)の23:59までよ。'),
    ('@onefive ほか／東京（ファンクラブ先行）', '@onefive ほか／東京（抽選の先行）'),
    ('00:00 あいらんど', '00:00 縁結びのゆかり様 2ndイベント 天音ゆかり／花岩香奈／湊みや／東京（抽選の先行）\n00:00 あいらんど'),
    ('10:00 Baby Boo／長野\n', '00:00 あつしバンド／WONDER CITY BOYS ほか／宮城（予約）\n10:00 Baby Boo／長野\n10:00 FUR／東京\n'),
    ('21:00 ルナティックモンスター', '21:00 馬場桜佑／岡山（前売り）\n21:00 ルナティックモンスター'),
    ('20:00 LadyPOP MixVeil／FRESH CHARM ほか／東京\n', '20:00 LadyPOP MixVeil／FRESH CHARM ほか／東京\n21:00 花いろは／東京（抽選の先行）\n'),
    ('22:00 MIRA DOLL／大阪\n', '22:00 MIRA DOLL／大阪\n22:00 ぜろから☆すた→と／愛知\n'),
    ('#ALONYS ', '#花いろは #ALONYS ')]}
for k, L in R.items():
    p = X + 'post/%s.txt' % k; s = io.open(p, encoding='utf-8').read()
    for a, b in L: assert s.count(a) == 1, (k, a, s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)
for x in (['mk_page_0101.py'], ['chk01.py']):
    q = subprocess.run([sys.executable, '-X', 'utf8', X + x[0]], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(x, q.returncode, q.stdout[:500], q.stderr[-500:])
import sys as _s; _s.path.insert(0, 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
print(E[74467]['dateLabel'], E[74470]['dateLabel'], E[68666].get('prefecture'), E[74717].get('prefecture'), E[68666]['links'])
print(io.open(X + 'all_0101.txt', encoding='utf-8').read())
