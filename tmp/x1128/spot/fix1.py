# -*- coding: utf-8 -*-
# 11/28 抜き打ち 🔴🟠 の直し（売り場の生の文字で確かめた分だけ・椿姫 52716 は別の係の結果待ち）
import html, io, os, re, shutil, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
import build_pia_entries as B
out = io.open('tmp/x1128/spot/fix1.txt', 'w', encoding='utf-8')

# 文珍は直す前にぴあの出演者を読み直す
t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', B.fetch('https://t.pia.jp/pia/event/event.do?eventCd=2641395')))))
m = re.search(r'お気に入り登録\s+(.+?)\s+公演期間', t)
bunchin = m.group(1).strip() if m else ''
out.write('文珍 ぴあの出演者＝「%s」\n' % bunchin)

def ins(v, after, new):
    if new in v:
        return v
    if after is None:
        return v[:-1] + '／' + new + '）'
    return v.replace(after + '／', after + '／' + new + '／', 1) if after + '／' in v else v.replace(after + '）', after + '／' + new + '）', 1)

LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1128'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    shutil.copy('index.html', 'index.html.bak_1128_spot')
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    def log(i, what, a, b):
        out.write('id%d %s：%s → %s\n' % (i, what, a, b))
    # 🔴 43316 HAGANE 熊本＝ぴあ「予定枚数終了」
    e = by[43316]
    for tk in e['tickets']:
        if '熊本' in tk['type'] and not tk.get('soldout'):
            tk['soldout'] = True; tk['soldoutSince'] = '2026-11-28'; log(43316, '売り切れの印', tk['type'], 'soldout')
    # 🔴 44232 SennaRin＝e+ 受付中は「先着★一般発売」・抽選プレオーダーは 11/1 で終了
    e = by[44232]
    for tk in e['tickets']:
        if tk['type'].startswith('抽選プレオーダー受付') and tk['date'] == '2027-03-23':
            a = tk['type']; tk['type'] = a.replace('抽選プレオーダー受付', '先着★一般発売', 1); log(44232, '受付名', a, tk['type'])
    # 🟠 会場の抜け（抜けた会場だけ足す）
    for i, after, new in [(4362, None, 'NHKホール'), (4362, None, 'グランキューブ大阪 メインホール'),
                          (4332, None, 'Zepp Haneda(TOKYO)'),
                          (53835, 'ニッショーホール', '愛知県芸術劇場 小ホール'),
                          (3542, 'Spotify O-Crest', '仙台MACANA')]:
        e = by[i]; a = e['venue']; e['venue'] = ins(a, after, new)
        if a != e['venue']:
            log(i, '会場', a, e['venue'])
    # 🟠 出演者の抜け
    for i, nv in [(42995, '森 恵／大坂孝之介／伊藤ハルトシ／浜崎賢太／原治武'),
                  (53835, '宮本慎也／三浦優奈／菊池柚花／英智／入来祐作／栗山巧／尾形崇斗／涌井秀章／阿部寿樹'),
                  (41825, 'もう中学生／ギャロップ／ですよ。／スマイル'),
                  (25248, '浜端ヨウヘイ／桑山哲也／鈴木健太／東幸治／ぬきたえいすけ')] + ([(45450, bunchin)] if bunchin == '桂文珍' else []):
        e = by[i]; a = e.get('artist'); e['artist'] = nv; log(i, '出演者', a, nv)
    s, end, _ = C.locate(text)
    new = text[:s] + C.dump(E, True, '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    out.write('CRCRLF %d\n' % new.count('\r\r\n'))
finally:
    os.remove(LK)
out.close()
print('ok')
