# 確かめの読みを直して増やす・一覧のすき間を詰める・予定表と覚え書きと commit の文（1回だけ回す）
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
N = list(json.load(open('js/ev_artists.json', encoding='utf-8'))['n'].values())
print('一覧にあるか：', {w: [x for x in N if w in x][:3] for w in ('高橋優', '中島みゆき')})
T = [('おおきたてつお', '大北哲央'), ('おおはぎやすし', '大萩康司'), ('きよづかしんや', '清塚信也'), ('ひかわきよし', '氷川きよし'), ('しゅんぷうていしょうた', '春風亭昇太'), ('やなぎやきょうたろう', '柳家喬太郎'), ('やがみじゅんこ', '八神純子'), ('いごしょうぎ', '囲碁将棋'), ('さんじゅうし', '三銃士'), ('とりはだみのる', '鳥肌実'), ('うえのたいじゅ', '上野大樹'), ('べっしょてつや', '別所哲也'), ('ざいにちふぁんく', '在日ファンク'), ('つつみつよし', '堤剛'), ('なつかわりみ', '夏川りみ'), ('さきひみゆ', '咲妃みゆ'), ('さやか', 'さや香'), ('びわこほーる', 'びわ湖ホール'), ('もりぐちひろこ', '森口博子'), ('かとうときこ', '加藤登紀子')]
T = [(y, w) for y, w in T if any(w in x for x in N)]
sub('tmp/x0101/council/test_list.py', [("['おおぎてつろう','大北哲央'],", ''), ("['おおぎやすし','大萩康司'],", ''), ("['けんじつむじゅん','怪奇'],", ''), ("['たかはしゆう','高橋優'],['なかじまみゆき','中島みゆき'],", ''.join(f"['{y}','{w}']," for y, w in T))])
sub('tools/build_artist_pages.py', [("#list li{--k:var(--p);margin:10px 0;", "#list li{--k:var(--p);margin:5px 0;")])
sub('plan.md', [('＝色の感想待ち（試し用', '▶ すちこが試した「検索バーをタップすると携帯のボタンが出て来て隠れない」「みとりずって入れたら検索結果ヒットしなかった」「漢字やカタカナに変換できないとダメよね」→ 窓を押しても携帯の文字盤は出さない・「漢字・カタカナで打つ」ボタンで切り替え・漢字1字ごとに何通りもの読みで探す に直した＝感想待ち（試し用')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('・白い部品に戻さない。', '・白い部品に戻さない。🆕同夜 すちこ「検索バーをタップすると携帯のボタンが出て来て隠れない」「みとりずって入れたらヒットしなかった」「漢字やカタカナに変換できないとダメよね」＝窓は inputmode=none・「漢字・カタカナで打つ」で携帯の文字盤に切り替え・漢字1字ごとの読みの表 KY（kanji_readings）で何通りでも当てる・読み違いの手直しは tools/artist_yomi.json。')])
t = io.open('tmp/x0101/council/msg_list.txt', encoding='utf-8').read(); i = t.index('\n')
io.open('tmp/x0101/council/msg_list.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：アーティスト一覧＝携帯の文字盤は切り替えボタンで・漢字は何通りもの読みで探せる（見取り図＝みとりず）' + t[i:])
