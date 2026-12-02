# -*- coding: utf-8 -*-
# 12/2 18:47 予約の締め：X の予約一覧の頭（画面に出る分）が OK をもらった文の頭と同じかを突き合わせる
import io, re, hashlib, glob, os
D = 'C:/Users/user/oshinavi/tmp/x1202/x/'
snips = [
 ('19:31', 'OSHINAVIの"12/3チケット発売"ピックアップ\n＼明日発売のスポーツ・舞台・舞台あいさつ／\n\n明日発売のスポーツと舞台、映画の舞台あいさつのまとめよ。\n令和8年度 天皇杯全日本レスリング選手権大会は、12/24(木)から12/27(日)までの駒沢オリンピック公園総合運動場 体育館の大会が、朝10時に一般発'),
 ('19:46', 'OSHINAVIの"12/3チケット発売"ピックアップ\n＼明日発売のお笑い・落語／\n\n明日発売のお笑いと落語のまとめよ。\n「久馬歩責任編集 月刊コント きよしヘレンダイヤモンド婚号」は、来年1/17(日)のなんばグランド花月の公演が、朝10時に一般発売なの。\nミキやザ・プラン9、西川きよしと西川ヘレンも出る'),
 ('20:01', 'OSHINAVIの"12/3チケット発売"ピックアップ\n＼明日発売のJ-POP・アイドル・ファンイベント／\n\n明日発売のJ-POPとアイドル、ファンイベントのまとめよ。\n半﨑美子は、来年3/27(土)と3/28(日)の石川の公演が、朝10時に一般発売なの。\n半﨑美子のコンサートは記事にも書いたから、OSHINAVIのトップか'),
 ('20:16', 'OSHINAVIの"12/3チケット発売"ピックアップ\n＼明日発売のクラシック・演歌・洋楽／\n\n明日発売のクラシックと演歌、洋楽のまとめよ。\n新日本フィルハーモニー交響楽団は、来年4月から再来年3月までの定期演奏会などの連続券が、朝10時から会員先行なの。\nミハイル・プレトニョフは、来年5/30(日)のミ'),
 ('20:31', 'OSHINAVIの"12/3チケット発売"ピックアップ\n＼梶裕貴も登壇予定 『コロニー／群体』プレミアム上映 明日10時に一般発売／\n\n明日の朝10時に一般発売になる、映画『コロニー／群体』の来日ゲスト登壇付きプレミアム上映のお知らせよ。\n『コロニー／群体』は、ヨン・サンホ監督の映画で、来年1/1(金)に'),
]
ok_hash = {}
for ln in io.open(D + 'post_hash.txt', encoding='utf-8'):
    p = ln.split()
    if len(p) > 1:
        ok_hash[p[0]] = p[1]
files = {}
for f in ('mat01.txt', 'mat02.txt', 'mat03.txt', 'mat04.txt', 'shu01.txt'):
    s = io.open(D + 'post/' + f, encoding='utf-8').read()
    ns = re.sub(r'\s+', '', s)
    h = hashlib.sha256(ns.encode('utf-8')).hexdigest()
    files[f] = (ns, h == ok_hash.get(f))
out = []
used = set()
for t, sn in snips:
    k = re.sub(r'\s+', '', sn)
    # X の画面は絵文字を画像にする＝innerText に出ない → 両方から絵文字を外して比べる
    EMO = re.compile('[\U0001F000-\U0001FAFF☀-➿️‍]')
    hit = [f for f, (ns, _) in files.items() if EMO.sub('', ns).startswith(EMO.sub('', k))]
    used.update(hit)
    out.append('%s %s 頭%d字 一致=%s' % (t, hit, len(k), bool(hit)))
for f, (ns, same) in files.items():
    out.append('%s 今のファイル＝OK時の指紋と同じ:%s 予約にある:%s' % (f, same, f in used))
io.open(D + 'check_sched.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok', all(x[1] for x in files.values()), len(used))
