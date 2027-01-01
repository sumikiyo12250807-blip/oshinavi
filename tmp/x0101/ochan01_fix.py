# 1/1 20時台 おっちゃんの抜き打ち30件＝売り場と公式で裏を取った分だけ直す（1回だけ回す）
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
L = 'tmp/x1112/index.lock'
fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan01'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s); B = {e['id']: e for e in E}
    # ① 浜田雅功展 7/10 10:00・12:00＝受付ページの券が「予定数終了」
    for i, n in ((72724, 63379), (72725, 63380)):
        k = B[i]['tickets'][0]; assert k['url'].endswith('79873/%d' % n) and not k.get('soldout')
        k['soldout'] = True; k['soldoutSince'] = '2027-01-01'
    # 展覧会＝売り場は「入場開始」
    for i in (72724, 72725, 72726, 72727, 72728, 72730, 72731, 72732, 72733, 72734):
        e = B[i]; assert e['dateLabel'].endswith(':00開演'), e['dateLabel']
        e['dateLabel'] = e['dateLabel'].replace('開演', '入場開始')
    # ② e+ の受付（ページで受付中を見た）
    for i, u, t, d, st in (
        (65984, 'https://eplus.jp/sf/detail/0248390001-P0030072P021001', '抽選2次プレオーダー受付（宮城 R9年 2/23公演）〜1/3 23:59', '2027-01-03', '2026-12-26'),
        (71937, 'https://eplus.jp/sf/detail/4653030001', '先着一般発売（東京 R9年 8/11公演）〜8/9 18:00', '2027-08-09', '2027-01-01'),
        (45984, 'https://eplus.jp/sf/detail/3993060001', '先着一般発売（広島 R9年 1/9公演）〜1/8 20:00', '2027-01-08', '2026-11-28')):
        e = B[i]; assert not e['links'].get('eplus') and len(e['tickets']) == 1
        e['tickets'][0].setdefault('url', e['links']['pia'])
        e['links']['eplus'] = u
        e['tickets'].append({'type': t, 'date': d, 'startDate': st, 'url': u})
    # ③ 出演者（落語協会・三島市民文化会館・東宝の公式）
    for i, x in (
        (65944, '三遊亭歌る多／古今亭菊千代／川柳つくし／古今亭駒子／蝶花楼桃花／林家つる子／柳家花ごめ／林家なな子／林家きよ彦／古今亭雛菊／吉原あさひ／入船亭ちゑり／林家きく姫／柳亭こみち／弁財亭和泉／春風亭一花／林家あんこ／古今亭佑輔／鈴々舎美馬／林家あい香'),
        (52356, '川平慈英／伊原剛志／彩乃かなみ'),
        (53898, '京本大我(東京公演のみ)／有澤樟太郎／伊藤あさひ／吉柳咲良／朝月希和／津田英佑／吉原光夫／マテ・カマラス／花總まり／吉沢梨絵／未来優希')):
        e = B[i]; assert e['artist'] == e['name'], i
        e['artist'] = x
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('check', C.check(s, out, E))
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    for i in (72724, 72725, 65984, 71937, 45984, 65944, 52356, 53898):
        print(i, B[i]['artist'][:40], B[i]['dateLabel'], [x['type'] + (' 売切' if x.get('soldout') else '') for x in B[i]['tickets']][:3])
finally:
    os.remove(L)
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
h = '- 🚀 ✅ 1/1 19:53 夜の push'; assert s.count(h) == 1
i = s.index(h)
s = s[:i] + ('- 📮 ✅ 1/1 20:03 Gmail の見回り＝お問い合わせ・売り場の返事 0・返事を書くものなし（ChatGPT は 1/3 に無料プランへ切り替わる＝おっちゃんの抜き打ちが続けられるかは未確認）'
  ' ▶ 👴 おっちゃんの30件＝優先1・追記19・未確認6・一致4 → 売り場と公式で裏を取って直した（tmp/x0101/ochan01_fix.py・commit だけ＝公開は 1/2 昼の push）＝① 浜田雅功展 7/10 10:00 の回が予定数終了＋12:00 の回も（おっちゃんの報告になかった分・ほかの8回は販売中）・10枚の「開演」を「入場開始」に ② e+ の受付が抜けていた3枚＝65984 黒夢 仙台（2次プレオーダー 〜1/3 23:59）・71937 上森祥平（〜8/9 18:00）・45984 Miiakiis 広島（〜1/8 20:00） ③ 出演者＝65944 落協レディース20人・52356 なにわシーサー’s・53898 モーツァルト！'
  ' ▶ 直さなかった＝SHAKALABBITS 宮城は e+ も「先着先行受付」でうちが合っている（おっちゃんは一般と書いていた）'
  ' ▶ 残り：ぴあだけのカードに e+ が抜けている形がほかにもあるはず＝夜中か平日昼に名前で e+ を引く／同じ日・同じ会場のぴあ2枚 61805⇔69728 ベイビーブー 4/23（eventCd が違う）・1776⇔4719⇔60412 ヨハン・シュトラウス') + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x0101/msg_ochan01.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：おっちゃんの抜き打ち30件＝売り場で裏を取って直した（浜田雅功展の売り切れ2回・e+ の受付3件・出演者3枚）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
