# -*- coding: utf-8 -*-
# 12/21 夜 おっちゃんの抜き打ちの直し（別の係が売り場の生のページで確かめた分だけ）
#  6910 城田優 12/23 大阪：出演＝公式 shirota-live26.jp「＜OSAKA＞ 菊地諒真 （Vivanz Eden） / SERINA」（清水美依紗・吉田広大は東京）
#  21390 カリソメ：e+ は「受付終了」＝予定枚数終了の字は無い → 売り切れの印を外す
#  36912 おまえらにメリークリスマス part 5：TIGET の題名は「…-part 5-」12/22」
#  53795 ヨハンナ：兵庫の会場＝公式 setagaya-pt.jp「兵庫県立芸術文化センター 阪急 中ホール」を会場の欄に足す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan21'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in text[:5000] else '\n'
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    e = by[6910]; assert e['artist'] == '城田優／清水美依紗／吉田広大', e['artist']
    e['artist'] = '城田優／菊地諒真（Vivanz Eden）／SERINA'
    e = by[21390]; t = e['tickets'][0]; assert t.get('soldout') is True
    t.pop('soldout', None); t.pop('soldoutSince', None)
    e = by[36912]; assert e['name'].endswith('12/21(moon)'), e['name']
    e['name'] = e['name'].replace('12/21(moon)', '12/22')
    e = by[53795]; assert '兵庫県立芸術文化センター' not in e['venue']
    e['venue'] = e['venue'].rstrip('）') + '／兵庫県立芸術文化センター 阪急 中ホール）'
    print(e['venue'])
    text = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('ok')
