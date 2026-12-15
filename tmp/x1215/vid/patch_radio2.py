# 12/15 すちこ「お笑いの方、奇想天外なことが起きてない」＝筋書きを作り直し（radio2_1219_NN）＋絵の下に読み札（radio_caps）
import io
P = 'C:/Users/user/oshinavi/tmp/video/mk_render1219.py'
s = io.open(P, encoding='utf-8').read()
s = s.replace("Downloads/radio_1219_[0-9][0-9].png", "Downloads/radio2_1219_[0-9][0-9].png")
CAPS = ['深夜2時 姐さんのラジオが始まるわよ', '今夜も お笑いの話 いくわよ', 'はがき「発売日を忘れて泣いてます」',
        '笑ったら マイクに吸い込まれた！', '電波に乗って 夜の町へ', 'アンテナ伝いに はがきの家へ',
        'ラジオから にょきっと登場！', 'はがきの主は ねこだった！', '発売日は oshinavi.jp よ',
        'ねこと一緒に 大はしゃぎ', '電波に乗って ブースへドスン', '朝 ねこから「取れたわ！」']
if 'radio_caps' not in s:
    s = s.replace("radio=True, ", "radio=True, radio_caps=%r, " % CAPS, 1)
io.open(P, 'w', encoding='utf-8').write(s)
R = 'C:/Users/user/oshinavi/tmp/video/stage_radio1219.py'
r = io.open(R, encoding='utf-8').read()
CAPCODE = '''        # 🆕12/15 読み札＝写真の下の端に、マスキングテープの帯で1行（送りが終わってから浮かぶ）
        caps = CFG.get('radio_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - 0.40) / 0.30))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype(FB, 44)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 74
                    bd = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rectangle((10, 10, bw + 9, bh + 9), fill=(252, 238, 196, 240), outline=(150, 90, 40, 255), width=2)
                    db.text((bw // 2 + 10, bh // 2 + 12), caps[k], font=fc, fill=(80, 30, 10, 255), anchor='mm')
                    bd = bd.rotate(-1.5 if k % 2 else 1.5, resample=Image.BICUBIC, expand=False)
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, FX_ + SPR + (PW_ - bd.width) // 2, FY_ + PH_ - bd.height - 8 + int(12 * (1 - a)))
'''
if 'radio_caps' not in r:
    r = r.replace("        # うっすら写真の四隅を暗く（フィルムの感じ）\n", CAPCODE)
io.open(R, 'w', encoding='utf-8').write(r)
print('ok', 'radio_caps' in s, 'radio_caps' in r)
