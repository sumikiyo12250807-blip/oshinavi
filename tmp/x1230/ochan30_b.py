# FANY で「予定数終了」を確かめた3件に売り切れの印（鍵の中で）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
W = {69992: '79749/63269', 70019: '78804/62447', 71691: '79026/62729'}
LK = 'tmp/x1112/index.lock'; t0 = time.time()
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan30'); os.close(fd); break
    except FileExistsError:
        if time.time() - t0 > 60: sys.exit('鍵が空かない')
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s); n = 0
    for e in E:
        for t in e['tickets']:
            if e['id'] in W and W[e['id']] in (t.get('url') or '') and not t.get('soldout'): t['soldout'] = True; t['soldoutSince'] = '2026-12-30'; n += 1
    assert n == 3, n
    o = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(o) == E and abs(len(o) - len(s)) < 400
    io.open('index.html', 'w', encoding='utf-8', newline='').write(o); print('直した', n)
finally: os.remove(LK)
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; h, r = s.split(nl, 1)
io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + '- 👴 12/30 17:1x おっちゃんの報告を読んだ（20:03 に読み直さない）＝優先3件（FANY 予定数終了＝69992 NMB48 1/1・70019 ロングコートダディ・71691 ドンデコルテ宮城）は売り場で確かめて売り切れの印（公開は夜の push）▶ まだ＝追記24件（TGG 2/16 の第二弾10組・組曲虐殺の2枚・五十嵐紅トリオ香川の重なり・BIGMAMA 宮城・尾崎裕哉 愛媛・WILD BLUE の券の名前・沼津の出演者の足し・あつし祭り AIHH ほか）とファンクラブ先行9組（乃木坂46 バースデーライブ 〜1/3・＝LOVE／≒JOY 1月 〜1/3・MADKID 〜1/4・SUI Event 〜1/11・TWiiNE 〜1/14 12:00・＝LOVE／≠ME と ≒JOY 2月 〜1/21・今井翼 1/30・2/12）＝おっちゃんの会話の 12/30 の所に URL あり・公式で裏を取って入れる' + nl
  + '- 🎨 12/30 17:1x すちこ「サイトのデザインを明るい感じに変える件、提案して欲しい 何種類か考えて」▶ 見本を何種類か作って見せる（tmp/x1230/design・サイトは変えない・OK のあと）' + nl + r)
