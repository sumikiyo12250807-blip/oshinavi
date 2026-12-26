# -*- coding: utf-8 -*-
# 抜き打ちのうち公式サイトで裏が取れた5件（会場・出演者・開演の時刻だけ。枠には触らない）
#  引数なし＝見るだけ／--apply＝鍵の中で index.html を書く
import io, os, re, sys, time, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
O = 'tmp/x1226/ochan/off/'
R = lambda f: io.open(O + f, encoding='utf-8').read()
tw = R('twintail_0.txt')
acts = []
for g in re.findall(r'第[一二三四]弾出演者：\n(.+)', tw):
    acts += [x.strip() for x in re.split(r'\s*/\s+', g)]   # 「トウトイナ。/ ベンジャス！」は前に空きがない・「STAiNY/SAISON」は割らない
assert len(acts) == len(set(acts)) and acts[:4] == ['まねきケチャ', 'わんふぁす！', 'トウトイナ。', 'ベンジャス！'], acts
venue = [x.strip() for x in re.search(r'会場：(.+)', tw).group(1).split(' / ')]
assert len(venue) == 5, venue
ic = R('ichikawa_0.txt')
assert '開演11:30' in ic and '開演15:00' in ic and '2027年2月7日' in ic
ow = re.search(r'\n出演\n(.+)\n(.+)\n', ic)
owarai = [x.strip() for x in (ow.group(1) + '、' + ow.group(2)).split('、')]
assert len(owarai) == 14, owarai
mk = R('maseki_0.txt'); assert '13:00開演' in mk and '16:00開演' in mk
assert '横浜銀蝿 翔' in R('haginaka_0.txt')
assert '帯広市民文化ホール　大ホール' in R('kyoryu_0.txt') and '札幌文化芸術劇場 hitaru' in R('kyoryu_1.txt')

def run(s):
    p, end, E = C.locate(s); E = copy.deepcopy(E); B = {e['id']: e for e in E}
    def put(i, name, **kw):
        e = B[i]; assert name in e['name'], (i, e['name'])
        for k, v in kw.items():
            if e.get(k) != v:
                print(i, e['name'], k, '\n   前', e.get(k), '\n   後', v); e[k] = v
    put(67601, 'ツインテールフェス2027', artist='／'.join(acts), venue='／'.join(venue), prefecture='東京')
    v = B[10479]['venue']
    if 'hitaru' not in v:
        assert v.endswith('）'); v = v[:-1] + '／帯広市民文化ホール 大ホール／札幌文化芸術劇場 hitaru）'
    put(10479, '恐竜ラボ', venue=v)
    put(36243, '萩中音楽祭', artist='かさまし娘／アジト／蓮沼ドラゴンズ／ダブルR／横浜銀蝿 翔')
    put(47951, '爆笑☆オン・パレード', artist='／'.join(owarai), dateLabel='2027年2月7日(日) 11:30／15:00開演')
    put(49264, '中津川', dateLabel='2027年3月28日(日) 13:00／16:00開演')
    y = s[:p] + C.dump(E, C.is_compact(s), '\r\n') + s[end:]
    C_ev = C.load(y); assert C_ev == E and len(E) == len(C.load(s)) and '\r\r\n' not in y and y.rstrip().endswith('</html>')
    return y

if '--apply' not in sys.argv:
    run(io.open('index.html', encoding='utf-8', newline='').read()); sys.exit(0)
LK = 'tmp/x1112/index.lock'
for _ in range(20):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_off5'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    sys.exit('鍵が空かない')
try:
    y = run(io.open('index.html', encoding='utf-8', newline='').read())
    io.open('index.html', 'w', encoding='utf-8', newline='').write(y); print('書いた')
finally:
    os.remove(LK)
