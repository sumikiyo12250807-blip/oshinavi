# 1/2 抜き打ちの直し：①会場の名前に地名が書いてある県ぬけ（会場が複数なら全部わかる時だけ）②落語・寄席のカードをお笑いにも出す ③74576 の枠の名前
#  見るだけ／--apply で鍵の中で書く
import collections, io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
P = [
 ('宮城', r'亘理|仙台'), ('沖縄', r'沖縄|国際通り|南風原町'), ('北海道', r'札幌'), ('栃木', r'とちぎ'), ('滋賀', r'皇子山'),
 ('埼玉', r'大宮公園|武蔵一宮 氷川神社|さいたま新都心|西川口|深谷市民文化会館'), ('千葉', r'幕張|柏ALIVE'), ('神奈川', r'本厚木|鎌倉|新横浜'),
 ('東京', r'新宿|[Ss]hinjuku|SHINJUKU|渋谷|[Ss]hibuya|SHIBUYA|池袋|下北沢|吉祥寺|秋葉原|AKIBA|Akiba|浅草|ASAKUSA|上野恩賜|上野AL|恵比寿|高円寺|Koenji|四谷|両国|高田馬場|大塚|水道橋|代々木|西荻|荻窪|白金高輪|神田スクエア|なかのZERO|せたがやがやがや|セシオン杉並|御徒町|日暮里|新大久保|新木場|三鷹市芸術|武蔵野芸能劇場|上智大学|千川びーちぶ|KOMAGOME|学芸大学|千駄ヶ谷|巣鴨|赤坂|東京スカイツリー|Zepp Haneda|歌舞伎町|新御茶ノ水|EX THEATER ROPPONGI|Spotify O-|サンシアター|東京・'),
 ('大阪', r'心斎橋|梅田|アメリカ村|江坂|ESAKA|OSAKA|堺Tick|阿倍野|十三GABU|SPAWORLD'), ('京都', r'京都'), ('兵庫', r'神戸|KOBE'),
 ('愛知', r'名古屋|NAGOYA|愛知・|大須|江南市民会館|新栄'), ('岐阜', r'揖斐川町|柳ヶ瀬'), ('三重', r'四日市'), ('長野', r'NAGANO'),
 ('広島', r'神辺文化会館'), ('福岡', r'福岡'), ('香川', r'高松'), ('石川', r'金沢'), ('福島', r'郡山'), ('熊本', r'シアーズホーム夢ホール'), ('群馬', r'高崎'), ('山形', r'米沢'), ('島根', r'松江'), ('鳥取', r'米子'), ('高知', r'高知'), ('宮城', r'仙台'),
]
def pref(v):
    out = []
    for part in [x for x in re.split(r'[／/]', v) if x.strip()]:
        hit = [p for p, r in P if re.search(r, part)]
        hit = list(dict.fromkeys(hit))
        if len(hit) != 1: return None
        if hit[0] not in out: out.append(hit[0])
    return '・'.join(out)
gs = lambda e: {e.get('genre')} | set(e.get('extraGenres') or []) | set(e.get('_extraGenres') or [])
RAKU = re.compile(r'落語|寄席|(?:三遊亭|柳家|林家|春風亭|古今亭|立川|笑福亭|神田伯山|桂).{0,12}(?:独演会|二人会|親子会)')
NG = re.compile(r'落語心中|星屑')
def plan(E):
    a = [(e, pref(e['venue'] or '')) for e in E if not e.get('prefecture') and e['date'] >= '2027-01-02' and e['genre'] != 'new' and '配信' not in (e['venue'] or '') and '他' not in (e['venue'] or '')]
    a = [(e, p) for e, p in a if p]
    b = [e for e in E if e['genre'] not in ('new', 'parking') and 'owarai' not in gs(e) and RAKU.search(e['name']) and not NG.search(e['name'])]
    return a, b
if '--apply' not in sys.argv:
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); a, b = plan(E)
    print('県', len(a)); [print(e['id'], p, '|', e['venue'][:60]) for e, p in a]
    print('お笑いにも', len(b)); [print(e['id'], e['genre'], e.get('extraGenres'), e['name'][:46], '|', e['artist'][:30], '|', e.get('_piaSub')) for e in b]
    print('owarai は extraGenres:', sum('owarai' in (e.get('extraGenres') or []) for e in E), '_extraGenres:', sum('owarai' in (e.get('_extraGenres') or []) for e in E))
    sys.exit()
SKIP = {int(x) for a in sys.argv if a.startswith('--skip=') for x in a[7:].split(',') if x}
LK = 'tmp/x1112/index.lock'
for _ in range(100):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix02'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); a, b = plan(E); by = {e['id']: e for e in E}; n = m = 0
    for e, p in a:
        if e['id'] not in SKIP: e['prefecture'] = p; n += 1
    for e in b:
        if e['id'] not in SKIP: e['extraGenres'] = list(e.get('extraGenres') or []) + ['owarai']; m += 1
    k = by[74576]['tickets']
    for t in k:
        for h, nm in (('20:00', 'Aチケット'), ('20:30', 'Bチケット')):
            if t['type'] == '一般販売（R9年 1/29公演）1/3 %s発売' % h: t['type'] = '一般販売（%s）（R9年 1/29公演）1/3 %s発売' % (nm, h)
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]; assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html'); print('県', n, 'お笑い', m, 'カード', len(E), [t['type'] for t in k])
finally: os.remove(LK)
