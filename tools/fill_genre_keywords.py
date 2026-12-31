# -*- coding: utf-8 -*-
# 名前・出演に「そのジャンルだと決まる言葉」があるのに、そのジャンルのボタンに出ないカードへ、ジャンルを足す（12/2 すちこ「ジャンル分け全部ちゃんと見て、振り分けがんばってください」）
#  怪談の直し（tools/fill_kaidan_genre.py）を全部のジャンルに広げた。直し方は memory feedback_genre_both_when_unclear＝売り場の札は主のまま・extraGenres に足す
#  言葉は「それが書いてあればそのジャンルで間違いない」ものだけ（推測で足さない）。ダンスは売り場の札だけ（memory feedback_dance_genre）＝ここでは触らない
#  使い方：python tools/fill_genre_keywords.py（見るだけ・tmp/fill_genre_keywords.txt）／ --apply（鍵の中）／ --apply --nolock（prepush の中）
import io, os, re, sys, time, collections
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
NOLOCK = '--nolock' in sys.argv
LK = R + 'tmp/x1112/index.lock'
# ジャンル → 名前（name）か出演（artist）にあれば決まる言葉。NG＝その言葉があっても別物になる言い回し
# 🆕12/2 下見で出演の欄からの取り違えが多かった（歌のグループ「サーカス」・バスケの「シャンソン化粧品」・出演に「演歌歌手」）＝言葉は公演名（name）だけで見る。
#   宝塚だけは出演の「宝塚歌劇◯組」も見る（元宝塚の人のディナーショーは外す）。マジックはアンパンマンの「マジックショー」など別物ばかり＝やめた
RULES = [
    ('kaidan', r'怪談|怪異', None, 'na'),
    # 🆕12/30 すちこ「怪が付いてたら怪談だよ」（西田どらやきの怪研部・ブクロ二人怪）。オペラ座の怪人・怪獣・怪しい集まり などは別物なので外す
    ('kaidan', r'怪', r'怪人|怪獣|怪しい|怪しげ|怪物|怪我|怪力|怪盗|怪傑|怪演|妖怪|呪怪列島', 'n'),
    # 🆕12/30 すちこ「キッズが一本もないの？アンパンマンとかそれ系の舞台とか」＝ミュージカルやクラシックの札の子ども向けもキッズに出す
    ('kids', r'アンパンマン|おかあさんといっしょ|おとうさんといっしょ|しまじろう|プリキュア|仮面ライダー|スーパー戦隊|ウルトラヒーローズ|ウルトラマン|すみっコぐらし|はらぺこあおむし|シルバニアファミリー|パンどろぼう|人形劇|[0０]歳から|[0０][才歳]からの|親子で楽し|親子で笑|親子のための|親子向け|親子リトミック|(?:こども|子ども|子供)のための|こども定期演奏会|こども音楽会|キッズコンサート|for キッズ|ファミリーミュージカル|ファミリーコンサート|ファミリークラシック|子ども寄席|キッズシアター|キッズミュージカル|ファミリー狂言|ズーラシアン|音楽の絵本|トドラー|マスクプレイ|絵本原画|絵本作家|サンリオキャラクターズ|恐竜ラボ|ケロポンズ', r'カラクリ人形劇|(?:前川清|木村家|吉家).{0,3}ファミリーコンサート', 'n'),
    # 12/31 抜き打ち 60554 大阪演劇祭＝FANY の札はお笑いだけ＝演劇のボタンに出ていなかった（15枚）
    ('engeki', r'演劇祭', None, 'n'),
    ('musical', r'ミュージカル|Musical|MUSICAL', None, 'n'),
    ('2.5ji', r'2\.5次元|２\.５次元', None, 'n'),
    ('takarazuka', r'宝塚歌劇|宝塚大劇場|東京宝塚劇場|宝塚バウホール', r'元宝塚歌劇団|元宝塚', 'na'),
    ('iceshow', r'アイスショー|オン・アイス|on [Ii]ce|ON ICE', None, 'n'),
    ('circus', r'ポップサーカス|木下大サーカス|キグレサーカス|現代サーカス|サーカスエコロジカル|シルク・ドゥ・ソレイユ', None, 'n'),
    ('hanabi', r'花火大会|花火祭|花火まつり|花火フェス', None, 'n'),
    ('seiyuu', r'声優', None, 'n'),
    ('vtuber', r'VTuber|Vtuber|バーチャルYouTuber|ホロライブ|hololive|にじさんじ', None, 'n'),
    ('vocaloid', r'ボカロ|ボーカロイド|初音ミク', None, 'n'),
    ('dinnershow', r'ディナーショー|ディナーショウ|DINNER SHOW|Dinner Show', None, 'n'),
    ('aisatsu', r'舞台挨拶', None, 'n'),
    ('dento', r'歌舞伎|能楽|狂言|文楽|雅楽|日本舞踊|和太鼓', r'歌舞伎町|いのうえ歌舞伎', 'n'),
    ('enka', r'演歌', None, 'n'),
    ('jazz', r'ジャズ|JAZZ|Jazz', r'ジャズダンス|JAZZ DANCE|Jazz Dance|ジャズ大名', 'n'),
    ('chanson', r'シャンソン', r'シャンソン化粧品|シャンソンVマジック|シャンソン姉さん', 'n'),
    ('douyou', r'童謡|唱歌', None, 'n'),
    ('gakusai', r'学園祭|大学祭', None, 'n'),
    ('talkshow', r'トークショー|トークライブ|トークイベント', None, 'n'),
    ('fanevent', r'ファンミーティング|ファンミ|握手会|サイン会', None, 'n'),
    ('fes', r'フェス|FES|Fes|FESTIVAL|Festival|フェスティヴァル', r'フェスティバル・オーケストラ|フェスティバルオーケストラ|フェスティバルホール|Festival Hall|FESTIVAL HALL|フェスへの道|FEST VAINQUEUR', 'n'),
]

def gs(e):
    return {e.get('genre')} | set(e.get('extraGenres') or [])

def targets(E, valid):
    out = collections.defaultdict(list)
    for e in E:
        if e.get('genre') in ('new', 'parking'):
            continue
        for g, pat, ng, fld in RULES:
            if g not in valid or g in gs(e):
                continue
            txt = (e.get('name') or '') + (' ／ ' + (e.get('artist') or '') if fld == 'na' else '')
            t2 = re.sub(ng, '', txt) if ng else txt
            if re.search(pat, t2) and not any(x is e for x in out[g]):
                out[g].append(e)
    return out

text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
gl = re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', text, re.S).group(1)
VALID = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', gl))
if not APPLY:
    T = targets(C.load(text), VALID)
    o = io.open(R + 'tmp/fill_genre_keywords.txt', 'w', encoding='utf-8')
    for g, pat, ng, fld in RULES:
        o.write('=== %s（%s）足す %d件\n' % (g, pat, len(T[g])))
        for e in T[g]:
            o.write('  id%s 主=%s 足し=%s ／ %s ／ %s\n' % (e['id'], e.get('genre'), e.get('extraGenres') or [], (e.get('name') or '')[:60], (e.get('artist') or '')[:30]))
    o.close()
    print('fill_genre_keywords: 足す %d件（%s）→ tmp/fill_genre_keywords.txt' % (sum(len(v) for v in T.values()), {g: len(v) for g, v in T.items() if v}))
    sys.exit(0)
while not NOLOCK:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fill_genre_keywords'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    T = targets(E, VALID)
    n = 0
    for g, es in T.items():
        for e in es:
            e['extraGenres'] = list(e.get('extraGenres') or []) + [g]; n += 1
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    if not NOLOCK:
        os.remove(LK)
print('fill_genre_keywords: 足した %d件 %s' % (n, {g: len(v) for g, v in T.items() if v}))
