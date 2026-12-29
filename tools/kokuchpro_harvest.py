# -*- coding: utf-8 -*-
"""こくちーずプロ（https://www.kokuchpro.com/）から、OSHINAVI に載っている出演者の講演会・トークショーを拾う。

  python tools/kokuchpro_harvest.py --names 40 --out tmp/x1202/collect/kokuchpro_try.json
  python tools/kokuchpro_harvest.py --names-file tmp/names.txt      … 名前の一覧（1行1人・# はコメント）
  python tools/kokuchpro_harvest.py --selftest                      … 名前の切り出し・一致の判定・ページの読み方の回帰テスト

## なぜこの形か（2026-12-02 すちこ OK・下調べ tmp/x1202/collect/survey.md の「2. こくちーずプロ」）

こくちーずプロは誰でも告知できるサイトで、全体はビジネスセミナーが多い。芸能人・文化人・声優・芸人・YouTuber の
講演会・トークショー（櫻庭露樹 徳島講演会 など）が混ざるが、ジャンルでは引けない（講演会は「心理学／スピリチュアル」
などに散らばる）。＝**OSHINAVI に載っている出演者の名前で RSS を引く**。

## 流れ

1. 名前の一覧＝index.html の EVENTS の artist 欄を「／」で割って作る。講演・トークに向くジャンルを先に並べる（TIER）。
   1文字・一般語（出演者多数・メンバー・未定…）・団体名（劇団・オーケストラ…）は外す。
2. 名前ごとに RSS `https://www.kokuchpro.com/s/q-<名前>.rss` を読む。
   🚨RSS の検索は**説明文のハッシュタグ**（#櫻庭露樹）にも当たる＝題に名前が無い分は読まない。
3. 題に名前が入っていて、開催日（範囲なら終わりの日）が今日以降の分だけ、詳細ページ `/event/<id>/` を読む。
   同じ名前が長い語の一部になっている（カタカナ・英数字が続く）分は「部分一致」で外す＝詳細も読まない。
4. 1リクエストごとに **3秒以上** あける（規約 第11条10号＝負荷をかけない）。
   robots.txt で止められている `/entry/` `/api/` `/mypage/` `/admin/` `/edit/` `/system/` `/jsx/` などは読まない（fetch で弾く）。

## 🚨持たない情報（規約 第11条12号＝利用者の情報を集めない・tmp/ は公開リポジトリ）

主催者（事務局）の名前・お問合せ先・メールアドレス・電話・住所の番地は**ファイルに書かない**。
事務局の欄は「名前が入っているか」の真偽だけを持つ（本人の出演の手がかり）。説明文も持たない（語があるかの真偽だけ）。
会場は名前と都道府県だけ。
"""
import argparse
import datetime
import html as _html
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://www.kokuchpro.com'
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) OSHINAVI-harvest'}
MIN_GAP = 3.0                       # 秒。1リクエストごとにこれ以上あける
ROBOTS_DENY = ('/entry/', '/jsx/', '/api/', '/mypage/', '/admin/', '/edit/', '/system/',
               '/mock/', '/maintenance/', '/error/')


def rootpath(p):
    return p if os.path.isabs(p) else os.path.join(ROOT, p)


# ────────────────────────────── 取りに行く ──────────────────────────────
_last = [0.0]


def fetch(url, tries=3):
    """3秒以上あけて読む。robots で止められている道は読まない。"""
    path = urllib.parse.urlparse(url).path
    if any(path.startswith(d) or ('/' + d.strip('/') + '/') in path for d in ROBOTS_DENY):
        raise ValueError('robots で止められている道: ' + path)
    for i in range(tries):
        wait = MIN_GAP - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        try:
            _last[0] = time.time()
            r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)
            return r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as ex:
            _last[0] = time.time()
            if ex.code in (403, 404) or i == tries - 1:     # 当たり0（404）・断られた（403）は読み直さない
                raise
            time.sleep(3.0 * (i + 1))
            continue
        except Exception:
            _last[0] = time.time()
            if i == tries - 1:
                raise
            time.sleep(3.0 * (i + 1))


def unesc(s):
    """こくちーずの RSS は &amp;amp;amp; のように二重三重にかかっていることがある＝変わらなくなるまで戻す。"""
    s = s or ''
    for _ in range(4):
        t = _html.unescape(s)
        if t == s:
            break
        s = t
    return s


def strip_tags(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s or '')).strip()


def nfkc(s):
    return unicodedata.normalize('NFKC', s or '')


# ────────────────────────────── 名前の一覧 ──────────────────────────────
# 講演・トークに向くジャンルを先に（index.html の genre 値）。同じ段の中は「載っている件数が多い順」。
TIER = {
    'talkshow': 1, 'seiyuu': 1, 'aisatsu': 1, 'fanevent': 1, 'youtuber': 1, 'vtuber': 1,
    'tiktoker': 1, 'kaidan': 1,
    'owarai': 2, 'dinnershow': 2, 'magic': 2,
    'idol': 3, 'engeki': 3, 'musical': 3, '2.5ji': 3, 'anime': 3, 'utaite': 3, 'other': 3,
    'takarazuka': 3, 'movie': 3,
}
OTHER_TIER = 4               # 上に無いジャンル（jpop・classic など）は最後
SKIP_GENRES = {'sports', 'parking', 'hanabi', 'gakusai'}     # 人の名前でない（チーム・場所）
# 一般語・役割・まとめ書き＝人の名前ではない
GENERIC = re.compile(
    r'多数|未定|^ほか$|^他$|ゲスト|メンバー|出演者|スタッフ|一同|^一$|^二$|^三$|後日|発表|'
    r'劇団|楽団|管弦楽|オーケストラ|交響|フィルハーモニー|合唱|吹奏楽|バレエ団|歌劇団|'
    r'フェス|ライブ|LIVE|Live|公演|イベント|トーク|上映|祭|大会|リーグ|ファイナリスト|'
    r'振り返り|記念|presents|Presents|PRESENTS|プロジェクト|実行委員|事務局|'
    r'作・|演出|脚本|原作|作曲|編曲|指揮|ピアノ\)|ほか\s*$|選抜|選手|チーム|'
    r'[：:「」『』〈〉【】《》<>＜＞]'
)
# 🆕2026-12-02 夜：人の名前でない言葉（地名・季節の言葉・一般名詞）。出演者の欄に入っていることがある
#   （試しでジャンルの RSS 215件に当てたら「クリスマス」「名古屋」「はじめ」だけが当たった）。名前**全体**がこれと同じ時だけ外す。
_PREF_FULL = ('北海道 青森県 岩手県 宮城県 秋田県 山形県 福島県 茨城県 栃木県 群馬県 埼玉県 千葉県 東京都 '
              '神奈川県 新潟県 富山県 石川県 福井県 山梨県 長野県 岐阜県 静岡県 愛知県 三重県 滋賀県 京都府 '
              '大阪府 兵庫県 奈良県 和歌山県 鳥取県 島根県 岡山県 広島県 山口県 徳島県 香川県 愛媛県 高知県 '
              '福岡県 佐賀県 長崎県 熊本県 大分県 宮崎県 鹿児島県 沖縄県').split()
PLACE_WORDS = set(_PREF_FULL) | {p[:-1] for p in _PREF_FULL if p != '北海道'} | set(
    '札幌 函館 旭川 仙台 盛岡 郡山 いわき 水戸 つくば 宇都宮 前橋 高崎 大宮 浦和 川越 所沢 船橋 柏 幕張 横浜 川崎 横須賀 相模原 '
    '新宿 渋谷 池袋 銀座 六本木 秋葉原 原宿 下北沢 吉祥寺 中野 高円寺 浅草 上野 品川 有楽町 お台場 立川 八王子 町田 '
    '甲府 松本 長岡 金沢 富山市 浜松 名古屋 栄 岐阜市 津 四日市 大津 京都市 大阪市 梅田 難波 なんば 心斎橋 天王寺 堺 '
    '神戸 姫路 尼崎 西宮 奈良市 岡山市 倉敷 広島市 福山 下関 高松 松山 高知市 博多 天神 小倉 北九州 熊本市 '
    '鹿児島市 那覇 日本 全国 関東 関西 東海 北陸 東北 九州 四国 中国 近畿 首都圏 海外 台湾 韓国 ソウル 上海 香港 '
    'Japan JAPAN Tokyo TOKYO Osaka OSAKA Nagoya NAGOYA Fukuoka FUKUOKA Sapporo SAPPORO Yokohama Kyoto Kobe'.split())
SEASON_WORDS = set(
    '春 夏 秋 冬 正月 お正月 新春 新年 年末 年始 年末年始 大晦日 元旦 クリスマス クリスマスイブ Xmas X\'mas Christmas CHRISTMAS '
    'バレンタイン ホワイトデー ハロウィン ハロウィーン Halloween 夏休み 冬休み 春休み お盆 七夕 節分 ひなまつり ひな祭り '
    'ゴールデンウィーク GW 母の日 父の日 敬老の日 こどもの日 卒業 入学 誕生日 バースデー 周年 記念日'.split())
COMMON_WORDS = set(
    'はじめ はじまり おわり スペシャル SPECIAL Special ゲスト GUEST Guest 特別ゲスト シークレット SECRET 未定 調整中 '
    'ワークショップ セミナー 講演 講演会 講座 コンサート ミュージカル 落語 落語会 漫才 コント 寄席 演芸 ショー SHOW Show '
    'パーティー パーティ PARTY Party カフェ ランチ ディナー ゲーム アニメ ダンス バレエ ジャズ ピアノ ギター ベース ドラム '
    'バイオリン ヴァイオリン チェロ フルート サックス 合唱団 朗読 映画 上映 展示 展覧会 写真 撮影 撮影会 交流会 '
    'ファン ファンクラブ 抽選 一般 先行 当日 前売 配信 オンライン 特典 グッズ 物販 サイン会 握手会 特典会 チェキ '
    'リリース リリースイベント ツアー TOUR Tour バンド BAND Band DJ MC VJ ALL STARS オールスターズ 有志 皆さん みんな '
    '子ども 子供 こども キッズ 親子 大人 おとな 学生 先生 アーティスト ARTIST シンガー 歌手 声優 芸人 俳優 女優 '
    'お笑い 音楽 演劇 舞台 映像 朗読劇 管楽器 弦楽器 打楽器 聖歌隊 少年少女 ユース 同窓会 卒業生 在校生 OB OG '
    # 名前の一覧（2026-12-02 の21,111人）を目で見て拾った、ただの言葉
    'VTuber Vtuber vtuber YouTuber hololive にじさんじ 大将 ホームタウン ポイント スマイル おにぎり サーカス ウルトラ '
    'わたし ともだち フレンズ チャイム タワー ダミー ポテト チョコ レモン めろん メロン さくら サクラ ひかり みどり '
    'もみじ くらげ テトリス リーフ グラム ダイヤ ジャンク ギャップ マッハ キセル サンデー イルカ ドール ワンワン '
    'げんき じんせい それから しっかり おばけ たんぽぽ ひまわり あそび いきもの おとうふ くつした'.split())
TEAM_OR_SHOW = re.compile(r'(タイガース|ライオンズ|ジャイアンツ|ホークス|カープ|ドラゴンズ|スワローズ|ベイスターズ|イーグルス|'
                          r'マリーンズ|ファイターズ|バファローズ|シリーズ|20[2-9]\d)$')   # 年の付いた催し名（AGESTOCK2026）。ヨネダ2000 は残す
SEASON_RE = re.compile(r'^(\d{1,2}月|第\d+回|vol\.?\d+|Vol\.?\d+|VOL\.?\d+|\d{4}年?)$')
KANA_ONLY = re.compile(r'^[ぁ-ゟ゠-ヿー]+$')


def not_person(s):
    """人の名前でない言葉なら理由を返す（名前**全体**で判定）。人の名前らしければ None。"""
    flat = nfkc(s).replace(' ', '')
    if flat in PLACE_WORDS or s in PLACE_WORDS:
        return '地名'
    if flat in SEASON_WORDS or s in SEASON_WORDS or SEASON_RE.match(flat):
        return '季節・暦の言葉'
    if flat in COMMON_WORDS or s in COMMON_WORDS or flat.upper() in {w.upper() for w in COMMON_WORDS if w.isascii()}:
        return '一般名詞'
    if TEAM_OR_SHOW.search(flat):
        return '球団・作品・催しの名前'
    if KANA_ONLY.match(flat) and len(flat) <= 2:
        return '2文字以下のカナだけ'
    return None


DROPPED = {}                 # 理由 → [名前…]（names_from_events が埋める・報告用）


TITLE_SUFFIX = re.compile(r'(トークショー|トークイベント|トークライブ|講演会|ファンミーティング.*)$')


def clean_name(raw):
    """artist 欄の1かたまりを人の名前に整える。整えられない（一般語など）なら None。"""
    s = nfkc(raw).strip()
    s = re.sub(r'\s*ほか\s*$', '', s)
    s = re.sub(r'[（(][^）)]*[）)]', '', s).strip()        # 楡井希実(日野下花帆役) → 楡井希実
    s = TITLE_SUFFIX.sub('', s).strip()                    # 福山潤トークショー → 福山潤
    s = re.sub(r'\s+', ' ', s)
    if not s or GENERIC.search(s):
        return None
    flat = s.replace(' ', '')
    if len(flat) < 2 or len(flat) > 16:
        return None
    if re.fullmatch(r'[\d\W_]+', flat):
        return None
    if s.count(' ') >= 2:                                  # 「山中真尋 日向朔公 細田健太」＝並べ書き
        return None
    return s


def split_artist(artist):
    out = []
    for part in re.split(r'[／/、,，・]\s*(?=\S)|　', artist or ''):
        n = clean_name(part)
        if n and n not in out:
            out.append(n)
    return out


def load_events(index_path):
    h = io.open(index_path, encoding='utf-8', newline='').read()
    m = re.search(r'  const EVENTS = (\[.*?\]);', h, re.S)
    return h, json.loads(m.group(1))


def names_from_events(events):
    """EVENTS から（名前, 段, 件数, ジャンル）を作り、段→件数の多い順に並べる。"""
    info = {}
    for e in events:
        gs = [e.get('genre')] + list(e.get('extraGenres') or [])
        if e.get('genre') == 'new' and e.get('_genre'):
            gs.append(e['_genre'])
        gs = [g for g in gs if g and g != 'new']
        if any(g in SKIP_GENRES for g in gs):
            continue
        tier = min([TIER.get(g, OTHER_TIER) for g in gs] or [OTHER_TIER])
        talk = any(TIER.get(g) == 1 for g in gs)
        # 「・」は名前の中にも出る（ザ・ニュースペーパー）＝「／」だけで割る
        for part in re.split(r'／', e.get('artist') or ''):
            n = clean_name(part)
            if not n:
                continue
            why = not_person(n)
            if why:
                lst = DROPPED.setdefault(why, [])
                if n not in lst:
                    lst.append(n)
                continue
            cur = info.setdefault(n, {'name': n, 'tier': tier, 'count': 0, 'talk': 0, 'genres': set()})
            cur['tier'] = min(cur['tier'], tier)
            cur['count'] += 1
            cur['talk'] += 1 if talk else 0
            cur['genres'].update(gs)
    # 🆕2026-12-02 夜：段 → 講演向きのジャンル（段1）のカードに出ている件数の多い順 → 2文字の名前は後ろ → 全体の件数の多い順
    rows = sorted(info.values(), key=lambda r: (r['tier'], -r['talk'], len(r['name'].replace(' ', '')) <= 2,
                                                -r['count'], r['name']))
    for r in rows:
        r['genres'] = sorted(r['genres'])
    return rows


# ────────────────────────────── 題と名前の一致 ──────────────────────────────
def cls(ch):
    if not ch:
        return 'none'
    o = ord(ch)
    if ch == '々' or 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF:
        return 'kanji'
    if 0x3041 <= o <= 0x309F:
        return 'hira'
    if 0x30A0 <= o <= 0x30FF:
        return 'kata'
    if ch.isascii() and ch.isalnum():
        return 'alnum'
    return 'other'


# 名前の前に来てよい漢字の語（「声優梶裕貴」）・後ろに来てよい語（「櫻庭露樹講演会」「ジャルジャルライブ」）
PRE_OK = re.compile(r'(声優|俳優|女優|芸人|講師|歌手|作家|漫画家|監督|出演|登壇|主演|司会|特別|元|新|祝)$')
POST_OK_KANJI = re.compile(r'^(講演|氏|先生|様|師匠|独演|単独|特別|主催|公開|公演|監修|出演|登壇|来場|来校|来館|'
                           r'生誕|朗読|講座|塾|新春|全国|初|直伝|一座|一門|劇場|寄席|落語|講談|漫才|浪曲|座談|対談|'
                           r'冬|夏|春|秋|年|月|大|小)')
POST_OK_KATA = re.compile(r'^(トーク|ライブ|ショー|セミナー|イベント|ナイト|スペシャル|ツアー|ワンマン|ファン|サイン|'
                          r'フェス|パーティ|ディナー|コンサート|リサイタル|フェア|ミーティング|オンライン|プレゼンツ|'
                          r'プロデュース|ステージ|ゼミ|サロン|カフェ|バースデー|クリスマス)')
POST_OK_HIRA = re.compile(r'^(の|と|さん|ちゃん|くん|さま|が|を|に|で|も|や|による|より|から|×)')
METHOD_SUFFIX = re.compile(r'^(式|流|風|派|系|似|的)')
NOT_APPEAR = re.compile(r'読書会|を読む|読む会|輪読|トリビュート|コピーバンド|カバーバンド|ものまね|モノマネ|そっくり|'
                        r'を語る|語る会|鑑賞会|上映会|ビューイング|オフ会|に学ぶ|から学ぶ|の言葉|名言|の生き方|'
                        r'成功法則|の哲学|の教え|を偲ぶ|追悼|をめぐって|研究会')


def name_variants(name):
    n = nfkc(name)
    vs = [n]
    if ' ' in n:
        vs += [n.replace(' ', ''), n.replace(' ', '　')]
    return vs


def match_title(name, title):
    """題に名前がそのまま出ているか。
    返り値 (kind, why)：kind は ok / partial（部分一致＝外す）/ maybe（迷う）/ none（題に無い）。"""
    t = nfkc(title)
    flat = nfkc(name).replace(' ', '')
    best = None
    for v in name_variants(name):
        start = 0
        while True:
            i = t.find(v, start)
            if i < 0:
                break
            start = i + 1
            prev, nxt = (t[i - 1] if i > 0 else ''), (t[i + len(v)] if i + len(v) < len(t) else '')
            pc, nc = cls(prev), cls(nxt)
            fc, lc = cls(v[0]), cls(v[-1])
            rest, before = t[i + len(v):], t[:i]
            kind, why = 'ok', ''
            # 前の字
            if pc == fc and pc in ('kata', 'alnum'):
                kind, why = 'partial', '前に%sが続く（%s%s）' % ('カタカナ' if pc == 'kata' else '英数字', prev, v)
            elif pc == fc == 'kanji' and not PRE_OK.search(before):
                kind, why = 'maybe', '前に漢字が続く（%s%s）' % (prev, v)
            elif pc == fc == 'hira':
                kind, why = 'maybe', '前にひらがなが続く（%s%s）' % (prev, v)
            # 後ろの字
            if kind == 'ok':
                if METHOD_SUFFIX.search(rest):
                    kind, why = 'maybe', '「%s%s」＝名前の付いた手法・まねの疑い' % (v, nxt)
                elif lc == nc == 'kata' and not POST_OK_KATA.search(rest):
                    kind, why = 'partial', '後ろにカタカナが続く（%s%s）' % (v, nxt)
                elif lc == nc == 'alnum':
                    kind, why = 'partial', '後ろに英数字が続く（%s%s）' % (v, nxt)
                elif lc == nc == 'kanji' and not POST_OK_KANJI.search(rest):
                    kind, why = 'maybe', '後ろに漢字が続く（%s%s）' % (v, nxt)
                elif lc == nc == 'hira' and not POST_OK_HIRA.search(rest):
                    kind, why = 'maybe', '後ろにひらがなが続く（%s%s）' % (v, nxt)
            rank = {'ok': 0, 'maybe': 1, 'partial': 2}[kind]
            if best is None or rank < best[0]:
                best = (rank, kind, why)
    if best is None:
        return 'none', '題に名前が無い'
    kind, why = best[1], best[2]
    if kind == 'ok':
        # 2026-12-29 かなだけの短い名前が別の語の一部に当たる（あきる→あきる野市・コンパス→心のコンパスを定め）
        if len(flat) <= 4 and all(cls(c) in ('hira', 'kata') for c in flat):
            i = t.find(flat)
            pv, rs = (t[i - 1] if i > 0 else ''), (t[i + len(flat):] if i >= 0 else '')
            if cls(pv) in ('hira', 'kata', 'kanji') or (cls(rs[:1]) == 'kanji' and not POST_OK_KANJI.search(rs)):
                return 'maybe', 'かなの短い名前＝別の語の疑い'
        if len(flat) <= 2:
            return 'maybe', '名前が2文字（同名・別の語の疑い）'
        if re.fullmatch(r'[A-Za-z0-9]{1,3}', flat):
            return 'maybe', '名前が英字3文字以下'
        m = NOT_APPEAR.search(t)
        if m:
            return 'maybe', '本人の出演と読めない語「%s」' % m.group(0)
    return kind, why


# ────────────────────────────── RSS ──────────────────────────────
DATE_RE = r'(\d{4})年\s*(\d{1,2})月\s*(\d{1,2})日(?:\s*[（(][^)）]*[)）])?'
TITLE_DATE = re.compile(r'\s*' + DATE_RE + r'\s*(\d{1,2}:\d{2})?\s*〜\s*(?:' + DATE_RE + r')?\s*(\d{1,2}:\d{2})?\s*$')


def iso(y, m, d):
    return '%04d-%02d-%02d' % (int(y), int(m), int(d))


def split_rss_title(title):
    """「櫻庭露樹 徳島講演会 2026年12月26日(土) 11:00〜18:00」→（題, 開始日, 終了日）。"""
    t = unesc(title).strip()
    m = TITLE_DATE.search(t)
    if not m:
        m2 = re.search(DATE_RE, t)
        if not m2:
            return t, None, None
        d = iso(*m2.groups())
        return t[:m2.start()].strip(), d, d
    s = iso(m.group(1), m.group(2), m.group(3))
    e = iso(m.group(5), m.group(6), m.group(7)) if m.group(5) else s
    return t[:m.start()].strip(), s, e


def parse_rss(xml):
    items = []
    for im in re.finditer(r'<item>(.*?)</item>', xml, re.S):
        blk = im.group(1)
        tm = re.search(r'<title>(.*?)</title>', blk, re.S)
        lm = re.search(r'<link>(.*?)</link>', blk, re.S)
        if not tm or not lm:
            continue
        title, sd, ed = split_rss_title(tm.group(1))
        items.append({'title': title, 'start': sd, 'end': ed, 'url': unesc(lm.group(1)).strip()})
    return items


EVENT_URL = re.compile(r'^https://www\.kokuchpro\.com/event/([A-Za-z0-9_\-]+)/(?:([0-9]+)/)?$')


# ────────────────────────────── 詳細ページ ──────────────────────────────
PREF47 = ('北海道 青森県 岩手県 宮城県 秋田県 山形県 福島県 茨城県 栃木県 群馬県 埼玉県 千葉県 東京都 '
          '神奈川県 新潟県 富山県 石川県 福井県 山梨県 長野県 岐阜県 静岡県 愛知県 三重県 滋賀県 京都府 '
          '大阪府 兵庫県 奈良県 和歌山県 鳥取県 島根県 岡山県 広島県 山口県 徳島県 香川県 愛媛県 高知県 '
          '福岡県 佐賀県 長崎県 熊本県 大分県 宮崎県 鹿児島県 沖縄県').split()


def short_pref(p):
    p = (p or '').strip()
    if p not in PREF47:
        return None
    return p if p == '北海道' else p[:-1]


def parse_dt_text(s):
    """「2026年12月26日(土) 11:00〜18:00」「2025年2月22日(土) 14:00 〜2025年3月8日(土) 18:30」
    →（開始日, 開始時刻, 終了日, 終了時刻）。読めない部分は None。"""
    s = nfkc(unesc(s))
    ds = list(re.finditer(DATE_RE, s))
    if not ds:
        return None, None, None, None
    sd = iso(*ds[0].groups())
    ed = iso(*ds[-1].groups()) if len(ds) > 1 else sd
    ts = re.findall(r'(\d{1,2}):(\d{2})', s)
    st = '%d:%s' % (int(ts[0][0]), ts[0][1]) if ts else None
    et = '%d:%s' % (int(ts[-1][0]), ts[-1][1]) if len(ts) > 1 else None
    return sd, st, ed, et


def parse_period(s):
    """「募集期間：2026年11月4日(水) 12:00〜2026年11月5日(木) 20:00」→ {start, start_time, end, end_time}"""
    s = nfkc(unesc(strip_tags(s)))
    m = re.search(DATE_RE + r'\s*(\d{1,2}:\d{2})?\s*〜\s*(?:' + DATE_RE + r')?\s*(\d{1,2}:\d{2})?', s)
    if not m:
        # 2026-12-29 「募集期間:〜2027年1月30日(土) 12:30」＝始まりが書いていない形（締切はある）。13件中10件を落としていた
        m = re.search(r'募集期間\s*[：:]\s*〜\s*' + DATE_RE + r'\s*(\d{1,2}:\d{2})?', s)
        if not m:
            return None
        hm = m.group(4).split(':') if m.group(4) else None
        return {'start': None, 'start_time': None, 'end': iso(*m.groups()[:3]),
                'end_time': '%d:%s' % (int(hm[0]), hm[1]) if hm else None}
    out = {'start': iso(m.group(1), m.group(2), m.group(3)), 'start_time': None,
           'end': iso(m.group(5), m.group(6), m.group(7)) if m.group(5) else None, 'end_time': None}
    if m.group(4):
        h, mi = m.group(4).split(':')
        out['start_time'] = '%d:%s' % (int(h), mi)
    if m.group(8):
        h, mi = m.group(8).split(':')
        out['end_time'] = '%d:%s' % (int(h), mi)
    return out


def seat_state(label):
    t = label or ''
    if re.search(r'満席|満員|定員|売切|完売|SOLD', t):
        return 'soldout'
    if re.search(r'受付終了|募集終了|終了|締切', t):
        return 'closed'
    if re.search(r'受付前|募集前|準備中|開始前', t):
        return 'unopened'
    if re.search(r'募集中|受付中|残り|わずか|キャンセル待ち', t):
        return 'live' if 'キャンセル待ち' not in t else 'waitlist'
    return 'unknown'


def parse_event(html, url):
    """詳細ページを読む。🚨主催者の名前・連絡先・住所の番地は返さない。"""
    out = {'url': url, 'title': None, 'start': None, 'start_time': None, 'end': None, 'end_time': None,
           'datetime_text': None, 'venue': None, 'prefecture': None, 'online': False,
           'charge': None, 'genre_big': None, 'genre_small': None, 'seats': [],
           'period': None, 'period_text': None, 'page_closed': False, 'dates': []}
    m = re.search(r'<h1 class="summary">(.*?)</h1>', html, re.S)
    if m:
        out['title'] = unesc(strip_tags(m.group(1)))
    m = re.search(r'<h2><span class="dtstart">(.*?)<span class="value-title" title="([^"]+)"', html, re.S)
    if m:
        out['datetime_text'] = unesc(strip_tags(m.group(1)))
        sd, st, ed, et = parse_dt_text(out['datetime_text'])
        out.update({'start': sd, 'start_time': st, 'end': ed, 'end_time': et})
        vm = re.match(r'(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})', m.group(2))
        if vm:                       # 機械の値（value-title）があればそれを開始の正にする
            out['start'] = '%s-%s-%s' % vm.groups()[:3]
            out['start_time'] = '%d:%s' % (int(vm.group(4)), vm.group(5))
    rows = {}
    tm = re.search(r'<table class="table table-condensed table-bordered">(.*?)</table>', html, re.S)
    if tm:
        for rm in re.finditer(r'<tr>\s*<th[^>]*>(.*?)</th>\s*<td>(.*?)</td>\s*</tr>', tm.group(1), re.S):
            rows[strip_tags(rm.group(1))] = rm.group(2)
    if '会場' in rows:
        out['venue'] = unesc(strip_tags(re.sub(r'<script.*?</script>', '', rows['会場'], flags=re.S))) or None
    if '料金制度' in rows:
        out['charge'] = unesc(strip_tags(rows['料金制度'])) or None
    if 'ジャンル' in rows:
        gs = [unesc(strip_tags(x)) for x in re.findall(r'class="event_genre_link[^"]*"[^>]*><span>(.*?)</span>', rows['ジャンル'], re.S)]
        out['genre_big'] = gs[0] if gs else None
        out['genre_small'] = gs[1] if len(gs) > 1 else None
    # 事務局は中身を持たない（呼ぶ側で「名前が入っているか」だけ見るために、ここで真偽の材料だけ返す）
    out['_organizer_text_for_check'] = unesc(strip_tags(re.sub(r'<a .*?</a>|<span class="text-attension">.*?</span>', '',
                                                                 rows.get('事務局', ''), flags=re.S)))
    rg = re.search(r'<p class="location">.*?<span class="region">(.*?)</span>', html, re.S)
    if rg:
        out['prefecture'] = short_pref(unesc(strip_tags(rg.group(1))))
    ld = re.search(r'"eventAttendanceMode":"([^"]+)"', html)
    if ld and 'Online' in ld.group(1) and 'Mixed' not in ld.group(1):
        out['online'] = True
    if not out['prefecture'] and re.search(r'オンライン|ZOOM|Zoom|zoom|配信', (out['venue'] or '')):
        out['online'] = True
    tk = re.search(r'<table class="table table-striped table-bordered tickets">(.*?)</table>', html, re.S)
    if tk:
        for rm in re.finditer(r'<td class="seat_name">(.*?)</td>\s*<td class="price">(.*?)</td>\s*<td>(.*?)</td>', tk.group(1), re.S):
            pv = re.search(r'class="value-title" title="(\d+)"', rm.group(2))
            lab = unesc(strip_tags(rm.group(3)))
            out['seats'].append({'name': unesc(strip_tags(rm.group(1))),
                                 'price': int(pv.group(1)) if pv else None,
                                 'label': lab, 'state': seat_state(lab)})
    pm = re.search(r'<div class="well">\s*(募集期間[：:].*?)</div>', html, re.S)
    if pm:
        out['period_text'] = nfkc(unesc(strip_tags(pm.group(1))))
        out['period'] = parse_period(pm.group(1))
    if re.search(r'<h4 class="text-center">\s*受付終了\s*</h4>', html):
        out['page_closed'] = True
    sel = re.search(r'<select class="select-control[^"]*select-link">(.*?)</select>', html, re.S)
    if sel:
        for om in re.finditer(r'<option data-href="([^"]+)"([^>]*)>(.*?)</option>', sel.group(1), re.S):
            vm = re.search(r'title="(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})', om.group(3))
            out['dates'].append({'url': unesc(om.group(1)), 'selected': 'selected' in om.group(2),
                                 'start': vm.group(1) if vm else None,
                                 'text': unesc(strip_tags(om.group(3)))})
    return out


def check_flags(ev, name):
    """持ち出さない文章（事務局・説明文）から、真偽だけを作って返す。文章そのものは捨てる。"""
    org = ev.pop('_organizer_text_for_check', '') or ''
    flat = nfkc(name).replace(' ', '')
    return {'organizer_has_name': bool(flat and flat in nfkc(org).replace(' ', ''))}


# ────────────────────────────── 本体 ──────────────────────────────
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--names', type=int, default=200, help='何人まで引くか（並びは段→件数の多い順）')
    ap.add_argument('--names-file', help='名前の一覧（1行1人・# はコメント）。指定すると index.html からは作らない')
    ap.add_argument('--skip', type=int, default=0, help='並びの頭から何人とばすか（続きを回すとき）')
    ap.add_argument('--index', default='index.html')
    ap.add_argument('--out', default='tmp/kokuchpro_harvest.json')
    ap.add_argument('--max-dates', type=int, default=6, help='複数日のイベントで、ほかの日のページを何枚まで読むか')
    a = ap.parse_args([x for x in sys.argv[1:] if x != '--selftest'])
    today = datetime.date.today().isoformat()

    _, events = load_events(rootpath(a.index))
    allrows = names_from_events(events)
    if a.names_file:
        want = [ln.strip() for ln in io.open(rootpath(a.names_file), encoding='utf-8') if ln.strip() and not ln.startswith('#')]
        byname = {r['name']: r for r in allrows}
        rows = [byname.get(n) or {'name': n, 'tier': None, 'count': 0, 'genres': []} for n in want]
    else:
        rows = allrows[a.skip:]
    rows = rows[:a.names] if a.names else rows

    per_name, found, skipped, errors = [], {}, [], []
    log = io.open(rootpath(a.out) + '.log', 'w', encoding='utf-8')
    for k, r in enumerate(rows, 1):
        name = r['name']
        # 🆕2026-12-02 夜：空白入りの名前は空白を抜いて引く（%20 だと 403 で断られる）。題との一致は空白あり・なし両方で見る
        u = '%s/s/q-%s.rss' % (BASE, urllib.parse.quote(nfkc(name).replace(' ', '')))
        try:
            items = parse_rss(fetch(u))
        except urllib.error.HTTPError as ex:
            if ex.code == 404:            # こくちーずは検索の当たり0件を 404 で返す＝エラーではなく「当たり0」
                items = []
            else:
                errors.append({'name': name, 'url': u, 'error': str(ex)[:120]})
                log.write('[%d/%d] %s RSS ERR %s\n' % (k, len(rows), name, str(ex)[:80]))
                continue
        except Exception as ex:
            errors.append({'name': name, 'url': u, 'error': str(ex)[:120]})
            log.write('[%d/%d] %s RSS ERR %s\n' % (k, len(rows), name, str(ex)[:80]))
            continue
        st = {'name': name, 'tier': r.get('tier'), 'count': r.get('count'), 'rss_items': len(items),
              'title_hits': 0, 'future_hits': 0, 'read': 0}
        for it in items:
            kind, why = match_title(name, it['title'])
            if kind == 'none':
                continue
            st['title_hits'] += 1
            um = EVENT_URL.match(it['url'])
            last = it['end'] or it['start']
            base = {'name': name, 'title': it['title'], 'start': it['start'], 'url': it['url']}
            if not last or last < today:
                skipped.append(dict(base, reason='開催日が過ぎた' if last else '題に開催日が無い'))
                continue
            st['future_hits'] += 1
            if not um:
                skipped.append(dict(base, reason='イベントのURLの形でない'))
                continue
            if kind == 'partial':
                skipped.append(dict(base, reason='部分一致：' + why))
                continue
            uid = um.group(1)
            if uid in found:
                if name not in found[uid]['names']:
                    found[uid]['names'].append(name)
                    found[uid]['match'].append({'name': name, 'kind': kind, 'why': why})
                continue
            try:
                ev = parse_event(fetch(it['url']), it['url'])
            except Exception as ex:
                errors.append({'name': name, 'url': it['url'], 'error': str(ex)[:120]})
                continue
            st['read'] += 1
            ev.update(check_flags(ev, name))
            ev['uid'] = uid
            ev['names'] = [name]
            ev['name_tier'] = r.get('tier')
            ev['name_genres'] = r.get('genres')
            # 詳細の題（日付なし）でも一致を確かめ直す（RSS の題と食い違うことがある）
            k2, w2 = match_title(name, ev.get('title') or it['title'])
            if k2 == 'none':
                k2, w2 = kind, why
            ev['match'] = [{'name': name, 'kind': k2, 'why': w2}]
            # 複数日のイベント＝今日以降のほかの日のページも読む（最大 --max-dates 枚）
            ev['date_pages'] = []
            others = [d for d in ev.get('dates') or [] if not d['selected'] and d.get('start') and d['start'] >= today]
            for d in others[:a.max_dates]:
                if not EVENT_URL.match(d['url']):
                    continue
                try:
                    dp = parse_event(fetch(d['url']), d['url'])
                    dp.pop('_organizer_text_for_check', None)
                    dp.pop('dates', None)
                    ev['date_pages'].append(dp)
                except Exception as ex:
                    errors.append({'name': name, 'url': d['url'], 'error': str(ex)[:120]})
            ev['dates_skipped'] = max(0, len(others) - a.max_dates)
            found[uid] = ev
        per_name.append(st)
        log.write('[%d/%d] %s RSS%d 題%d これから%d 読んだ%d\n' % (k, len(rows), name, st['rss_items'],
                                                              st['title_hits'], st['future_hits'], st['read']))
        log.flush()
    log.close()
    json.dump({'run': datetime.datetime.now().isoformat(timespec='seconds'), 'today': today,
               'names_total': len(allrows),
               'names_dropped': {k: {'count': len(v), 'samples': v[:20]} for k, v in DROPPED.items()},
               'per_name': per_name, 'events': list(found.values()),
               'skipped': skipped, 'errors': errors},
              io.open(rootpath(a.out), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.stderr.write('kokuchpro_harvest: names=%d events=%d skipped=%d errors=%d -> %s\n'
                     % (len(per_name), len(found), len(skipped), len(errors), a.out))


# ────────────────────────────── 自己テスト ──────────────────────────────
def _selftest():
    # 名前の切り出し
    assert split_artist('楡井希実(日野下花帆役)／野中ここな(村野さやか役)') == ['楡井希実', '野中ここな']
    assert clean_name('出演者多数') is None and clean_name('若手芸人多数') is None and clean_name('メンバー') is None
    assert clean_name('一') is None and clean_name('劇団四季') is None
    assert clean_name('福山潤トークショー') == '福山潤'
    assert clean_name('作・演出：後藤ひろひと') is None
    assert clean_name('間寛平　ほか') == '間寛平', clean_name('間寛平　ほか')
    assert clean_name('キングオブコント2026　ファイナリスト（後日追加発表）') is None
    assert clean_name('ザ・ニュースペーパー') == 'ザ・ニュースペーパー'
    rows = names_from_events([
        {'artist': '梶裕貴', 'genre': 'talkshow'}, {'artist': '梶裕貴', 'genre': 'seiyuu'},
        {'artist': 'ジャルジャル', 'genre': 'owarai'}, {'artist': '某FC', 'genre': 'sports'},
        {'artist': '愛美', 'genre': 'seiyuu'}, {'artist': 'バンドA', 'genre': 'jpop'}])
    assert [r['name'] for r in rows] == ['梶裕貴', '愛美', 'ジャルジャル', 'バンドA'], [r['name'] for r in rows]
    # 人の名前でない言葉（地名・季節・一般名詞・2文字以下のカナだけ）を外す
    assert not_person('名古屋') == '地名' and not_person('東京') == '地名' and not_person('TOKYO') == '地名'
    assert not_person('クリスマス') == '季節・暦の言葉' and not_person('12月') == '季節・暦の言葉'
    assert not_person('はじめ') == '一般名詞' and not_person('Special') == '一般名詞'
    assert not_person('ゆず') == '2文字以下のカナだけ'
    assert not_person('阪神タイガース') == '球団・作品・催しの名前' and not_person('AGESTOCK2026') == '球団・作品・催しの名前'
    assert not_person('ヨネダ2000') is None
    assert not_person('VTuber') == '一般名詞' and not_person('hololive') == '一般名詞'
    assert not_person('櫻庭露樹') is None and not_person('ジャルジャル') is None and not_person('名古屋章') is None
    rows = names_from_events([{'artist': 'クリスマス／名古屋／櫻庭露樹', 'genre': 'talkshow'}])
    assert [r['name'] for r in rows] == ['櫻庭露樹'] and 'クリスマス' in DROPPED['季節・暦の言葉']
    # 講演向きのジャンルに出ている件数が多い人を先に
    rows = names_from_events([{'artist': 'A山太郎', 'genre': 'owarai', 'extraGenres': ['talkshow']},
                              {'artist': 'B川花子', 'genre': 'talkshow'}, {'artist': 'B川花子', 'genre': 'talkshow'},
                              {'artist': 'A山太郎', 'genre': 'owarai'}, {'artist': 'A山太郎', 'genre': 'owarai'}])
    assert [r['name'] for r in rows] == ['B川花子', 'A山太郎'], [r['name'] for r in rows]
    # 題との一致
    assert match_title('櫻庭露樹', '櫻庭露樹 徳島講演会')[0] == 'ok'
    assert match_title('櫻庭露樹', '櫻庭露樹講演会 in 愛媛')[0] == 'ok'
    assert match_title('櫻庭露樹', '若山陽一郎 最強の人たらし術')[0] == 'none'
    assert match_title('ジャルジャル', 'ジャルジャルライブ2027')[0] == 'ok'
    assert match_title('ホシアツメ', 'ホシアツメル会')[0] == 'partial'        # 後ろにカタカナが続く＝別の語
    assert match_title('アツメ', 'ホシアツメ定期公演')[0] == 'partial'
    assert match_title('AKB', 'TAKB48 交流会')[0] == 'partial'
    assert match_title('梶裕貴', '声優梶裕貴トークショー')[0] == 'ok'
    assert match_title('愛美', '愛美 トークライブ') == ('maybe', '名前が2文字（同名・別の語の疑い）')
    assert match_title('櫻庭露樹', '櫻庭露樹さんの本を読む会')[0] == 'maybe'
    assert match_title('櫻庭露樹', '櫻庭露樹式 開運セミナー')[0] == 'maybe'
    assert match_title('寺島 惇太', '寺島惇太 トークイベント')[0] == 'ok'
    assert match_title('立川談春', '立川談春独演会')[0] == 'ok'
    assert match_title('桂宮治', '桂宮治師匠の落語会')[0] == 'ok'
    # RSS の題
    assert split_rss_title('櫻庭露樹 徳島講演会 2026年12月26日(土) 11:00〜18:00 ') == ('櫻庭露樹 徳島講演会', '2026-12-26', '2026-12-26')
    assert split_rss_title('@名古屋 2/22若山陽一郎 &amp;  小野マッチ の講演会 2025年2月22日(土) 14:00 〜2025年3月8日(土) 18:30 ')[1:] == ('2025-02-22', '2025-03-08')
    assert split_rss_title('マッチと美術館&amp;amp;amp;お話会】2025年4月5日(土) 12:00〜16:30 ')[0] == 'マッチと美術館&お話会】'
    xml = ('<rss><channel><item><title>A 講演 2026年12月26日(土) 11:00〜18:00 </title>'
           '<link>https://www.kokuchpro.com/event/abc/</link><description>#x</description></item></channel></rss>')
    assert parse_rss(xml) == [{'title': 'A 講演', 'start': '2026-12-26', 'end': '2026-12-26',
                               'url': 'https://www.kokuchpro.com/event/abc/'}]
    assert EVENT_URL.match('https://www.kokuchpro.com/event/match45rem/')
    assert not EVENT_URL.match('https://www.kokuchpro.com/event/abc/entry/')
    assert match_title('あきる', '双極の集い in あきる野プレーリー')[0] == 'maybe'
    assert match_title('コンパス', '心のコンパスを定める2日間')[0] == 'maybe'
    assert parse_period('募集期間：〜2027年1月30日(土) 12:30') == {'start': None, 'start_time': None, 'end': '2027-01-30', 'end_time': '12:30'}
    # 募集期間
    assert parse_period('募集期間：2026年11月4日(水) 12:00〜2026年11月5日(木) 20:00') == \
        {'start': '2026-11-04', 'start_time': '12:00', 'end': '2026-11-05', 'end_time': '20:00'}
    assert parse_dt_text('2025年2月22日(土) 14:00 〜2025年3月8日(土) 18:30') == ('2025-02-22', '14:00', '2025-03-08', '18:30')
    assert parse_dt_text('2026年12月26日(土) 11:00〜18:00') == ('2026-12-26', '11:00', '2026-12-26', '18:00')
    # robots
    try:
        fetch(BASE + '/event/abc/entry/')
        raise AssertionError('robots の道を読んでしまう')
    except ValueError:
        pass
    # 詳細ページ（形だけの見本）
    h = ('<h1 class="summary">櫻庭露樹 徳島講演会</h1>'
         '<h2><span class="dtstart">2026年12月26日(土) 11:00〜18:00<span class="value-title" title="2026-12-26T11:00:00+0900"></span></span></h2>'
         '<table class="table table-condensed table-bordered"><tr>\n  <th width="120">会場</th>\n  <td><a href="x" class="fn org">徳島県立21世紀館 イベントホール</a></td>\n</tr>'
         '<tr>\n  <th>料金制度</th>\n  <td>有料イベント</td>\n</tr>'
         '<tr>\n  <th>ジャンル</th>\n  <td><a href="g" class="event_genre_link category"><span>心理学／スピリチュアル</span></a> &gt; '
         '<a href="g2" class="event_genre_link category"><span>スピリチュアル</span></a></td>\n</tr>'
         '<tr>\n  <th>事務局</th>\n  <td>\n    櫻庭露樹事務局 <a href="c">お問合せ</a>\n  </td>\n</tr></table>'
         '<p class="location"><a class="fn org">徳島県立21世紀館</a>（<span class="adr"><span class="region">徳島県</span><span class="locality">徳島市</span></span>）</p>'
         '<select class="select-control input-width-xxlarge select-link"><option data-href="https://www.kokuchpro.com/event/abc/" selected>'
         '<span class="dtstart">2026年12月26日(土)<span class="value-title" title="2026-12-26T11:00:00+0900"></span></span></option></select>'
         '<table class="table table-striped table-bordered tickets"><tr><th>イベントチケット</th></tr>'
         '<tr class="hoffer">\n<td class="seat_name">一般席(前売)カード払い          </td>\n<td class="price">￥9,900<span class="value-title" title="9900"></span>\n</td>\n'
         '<td>\n<span class="label label-info">募集中</span>          </td>\n</tr></table>'
         '<div class="well">募集期間：2026年12月1日(火) 00:00〜2026年12月25日(金) 23:59</div>'
         '<div class="alert alert-success">\n  <h4 class="text-center">受付終了</h4>\n</div>')
    ev = parse_event(h, 'https://www.kokuchpro.com/event/abc/')
    assert ev['title'] == '櫻庭露樹 徳島講演会' and ev['start'] == '2026-12-26' and ev['start_time'] == '11:00'
    assert ev['end_time'] == '18:00' and ev['venue'] == '徳島県立21世紀館 イベントホール' and ev['prefecture'] == '徳島'
    assert ev['genre_big'] == '心理学／スピリチュアル' and ev['genre_small'] == 'スピリチュアル'
    assert ev['seats'] == [{'name': '一般席(前売)カード払い', 'price': 9900, 'label': '募集中', 'state': 'live'}], ev['seats']
    assert ev['period'] == {'start': '2026-12-01', 'start_time': '0:00', 'end': '2026-12-25', 'end_time': '23:59'}, ev['period']
    assert ev['page_closed'] is True and ev['dates'][0]['selected'] and ev['dates'][0]['start'] == '2026-12-26'
    fl = check_flags(ev, '櫻庭露樹')
    assert fl == {'organizer_has_name': True} and '_organizer_text_for_check' not in ev
    print('selftest OK: names / tier order / title match / RSS / period / robots / detail page')


if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    if '--selftest' in sys.argv:
        _selftest()
        sys.exit(0)
    main()
