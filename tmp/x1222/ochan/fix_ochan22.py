# -*- coding: utf-8 -*-
# 12/22 夜 おっちゃんの抜き打ちの直し（別の係が売り場・公式の生のページで確かめた分だけ＝verify_1222.md）
#  63156 Dendrobium：TIGET「※月面ジャンクションは出演キャンセルとなりました。」→ 出演から外す
#  632 尾崎亜美 2026：徳武孝音は終わった京都 11/3・神戸 11/28 だけ（公式 live-1）→ 出演から外す
#  53573 YOUR FES：公式 mercywoodpecker.com/live の出演に Enfants・るっきんぐぶれいく（O.A.）
#  62168 LOCALISM#15：売り場の表記は「シュガードーナツ」
#  70610 SAPPORO GIRLS FLIGHT：枠の括弧に県（北海道）が無い
#  38657／45909 河口恭吾／井手麻理子：e+ に林立夫・市川祥治・佐藤克彦／ぴあのカードは主役2人が抜けていた（1枚にまとめるのは明日の朝）
import io, os, sys, time
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan22'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in text[:5000] else '\n'
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    e = by[63156]; assert '／月面ジャンクション' in e['artist']
    e['artist'] = e['artist'].replace('／月面ジャンクション', '')
    e = by[632]; assert e['artist'].endswith('／徳武孝音(g)')
    e['artist'] = e['artist'][:-len('／徳武孝音(g)')]
    e = by[53573]; assert e['artist'] == 'THE&／Mercy Woodpecker', e['artist']
    e['artist'] = 'THE&／Mercy Woodpecker／Enfants／るっきんぐぶれいく（O.A.）'
    e = by[62168]; assert '／シュガドーナツ／' in e['artist']
    e['artist'] = e['artist'].replace('／シュガドーナツ／', '／シュガードーナツ／')
    e = by[70610]; t = e['tickets'][0]; assert '（R9年 1/9公演）' in t['type'], t['type']
    t['type'] = t['type'].replace('（R9年 1/9公演）', '（北海道 R9年 1/9公演）')
    e = by[38657]; assert e['artist'] == '河口恭吾/井手麻理子'
    e['artist'] = '河口恭吾／井手麻理子／林立夫／市川祥治／佐藤克彦'
    e = by[45909]; assert e['artist'] == '林立夫(ds)／市川祥治(g)／佐藤克彦(g)'
    e['artist'] = '河口恭吾／井手麻理子／林立夫(ds)／市川祥治(g)／佐藤克彦(g)'
    text = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('ok')
