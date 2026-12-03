# -*- coding: utf-8 -*-
"""登録の「枠の外」の欄を見る番人。2026-10-09 新設。

  python tools/gate_fields.py          … 全件を見る（exit 0＝健全／1＝要対応）
  python tools/gate_fields.py --ids 1,2

## なぜ要るか（2026-10-09 ユーザー「振り分けの時ゲートくぐっても間違えてるってこと？」）

reconcile_pia・gate_*_slots は「枠が売り場と合っているか」しか見ない。次の3つは**ゲートを通って振り分けまで届いていた**：

- A 名前の欄（artist/name）に URL が入っている（id27418＝livePocket の出演者欄が YouTube の URL）
- B 会場は1つなのに県が「全国」（23610 華優希＝都市センターホテル／32851 起雲閣／ぴあ「海外」の韓国公演）
- C カードの日付（ev.date）が、枠に書いた最後の公演日より前＝**千秋楽より前に画面から消える**
  （郷ひろみ・アンダーグラフ・HY など53件。足し込みで後日の公演が増えても date を伸ばしていなかった／
    TIGET はカードの日付が受付の日になっていた8件）

## 🆕2026-10-09 夜 抜き打ち30件（ズレ19件）の原因から足した型
- D FANY の公演名が「・・・」で切れている（19789）＝原因はビルダーが公演の name（長いと切られる）を使っていた
  → build_fany_entries.full_name()（event.name＋sub_name）に直した。番人は FANY のリンクを持つ件だけ見る
- F 会場が「設定中」「調整中」のまま（livePocket 31526）
- H 発売日を過ぎたのに締切が無い枠が画面に出ている（ぴあ 29203 ほか45枠）＝ヒール漏れ。画面に出る枠（date＞＝今日）だけ数える
- （livePocket の「1受付＝1枠」で入場券の売り切れ・2部が消えた型はビルダー側で直した＝券種ごとに1枠）
- （全角数字は売り場自身の表記なので数えない＝直しても毎日の見直しで戻る）

## 決まり
- B の除外＝配信・全国の上映劇場・WEB受験・全国の店舗で使える券（TBC 9271〜9273）
- C は「最後の公演日が今日以降」だけ数える（もう終わった組は画面に関係しない）
- 直し方の雛形＝tmp/x1009/fix_fields.py（A/B）・fix_c.py（C）・fix_tiget_dates.py（TIGET）
"""
import datetime, io, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# 🆕2026-11-04 名前にフェス（[[feedback_fes_definition]]＝フェス／フェスティバル／FES／FESTIVAL）。英字は前後が英字でない時だけ（Professor に当てない）
FES_NAME = re.compile(r'フェス|(?<![A-Za-z])(?:FES|FESTIVAL|Fes|Festival|fes|festival)(?![a-z])')
import fill_slot_pref as FSP  # noqa: E402
import fill_entry_pref as FEP  # noqa: E402

ROOT = 'C:/Users/user/oshinavi/'
B_OK = {9271, 9272, 9273}  # TBC＝全国の店舗で使える券
# 2026-10-23 時刻つき（「11/21 10:30開場）」「9/24 18:30公演）」）も読む＝16679 ジョナス・メカス（TIGET）を素通りしていた
PAT = re.compile(r'（[^（）]*?(R9年\s*)?(\d{1,2})/(\d{1,2})(?:[〜・](R9年\s*)?(\d{1,2})/(\d{1,2}))?(?:\s*\d{1,2}:\d{2})?(?:公演|開場|開演)）')


# M 🆕2026-10-26 出演者の欄が公演名のまま（抜き打ち 30件中7件＝藤井風「藤井風 ピアノリサイタル」・VAMPIRE ROSE「…定期公演ワンマン」
#   ・不忠臣蔵・ズーラシアン ほか。ぴあ・e+ の組み立てが一覧の見出しを出演者にしていた＝10/26 に組み立ては直した）
#   ＝出演者の欄（1組だけの時）に公演の言葉がある。本物の名前（ツートライブ・ゴリラ祭ーズ）は tools/artist_ok.txt に1行ずつ
ARTIST_TITLE = re.compile(r'公演|ライブ|LIVE|Live|リサイタル|独演会|定期|ツアー|TOUR|Tour|コンサート|生誕|記念|presents|'
                          r'[Vv]ol\.|VOL\.|第\d+回|「|『|【|〜|～|ワンマン|ONEMAN|オンライン|配信')


def slot_span(t, lo=None, hi=None):
    """枠の括弧の公演日 → (d1, d2)。読めなければ None。
    🆕2026-11-05 年の書いていない括弧（TIGET「（大阪 12/30公演）」＝実は 2027年）は 2026年と読むと会期の前に出る。
    会期（lo〜hi）が分かっている時は、1年後に読めば会期に入るならそちらで読む（45783・13228・28093 の誤検出）"""
    mm = PAT.search(t.get('type') or '')
    if not mm:
        return None
    d1 = '%d-%02d-%02d' % (2027 if mm.group(1) else 2026, int(mm.group(2)), int(mm.group(3)))
    d2 = ('%d-%02d-%02d' % (2027 if (mm.group(4) or mm.group(1)) else 2026, int(mm.group(5)), int(mm.group(6)))) if mm.group(5) else d1
    if lo and hi and not (mm.group(1) or mm.group(4)) and d1 < lo:
        n1, n2 = str(int(d1[:4]) + 1) + d1[4:], str(int(d2[:4]) + 1) + d2[4:]
        if lo <= n1 and n2 <= hi:
            return n1, n2
    return d1, d2


def _artist_ok():
    try:
        return {l.strip() for l in io.open(ROOT + 'tools/artist_ok.txt', encoding='utf-8') if l.strip() and not l.startswith('#')}
    except FileNotFoundError:
        return set()


def _artist_nocast():
    """売り場を見たが出演者の記載が無かった id（tools/refetch_artist.py --apply が書く）＝公演名のままで正しい"""
    try:
        return json.load(io.open(ROOT + 'tools/artist_nocast.json', encoding='utf-8'))
    except FileNotFoundError:
        return {}


_NOCAST = None


def artist_looks_like_title(e, ok=None):
    global _NOCAST
    if _NOCAST is None:
        _NOCAST = _artist_nocast()
    a = (e.get('artist') or '').strip()
    if not a or '／' in a:
        return False
    # 🆕2026-11-21（抜き打ち 49334）＝「記載なし」の記録は永久の免除にしない＝売り場があとで出演者を足す（11/7 記載なし → 11/21 には3組）
    #   ＝記録から14日を過ぎたら、もう一度 M に出して取り直させる
    nc = _NOCAST.get(str(e['id']))
    if nc:
        m = re.search(r'(\d{4}-\d{2}-\d{2})', nc)
        if not m or (datetime.date.today() - datetime.date.fromisoformat(m.group(1))).days <= 14:
            return False
    if a in (ok if ok is not None else _artist_ok()):
        return False
    # 🆕2026-11-21（抜き打ち 51168）＝言葉の網に掛からない題名（「新春 ジャニスの弾き語り新年会 1日目 石坪日菜/…」）＝出演者の欄が公演名と同じで、長くて空白か「/」がある
    if a == (e.get('name') or '').strip() and len(a) >= 15 and re.search(r'[\s/]', a):
        return True
    # 🆕2026-11-29（抜き打ち 55470 爆笑お笑いフェスin加茂・44842 俺たちのヴァイブレイトショウ(笑)）
    #   ＝言葉の網に「フェス・ショー」が無かった／公演名の末尾の「(笑)」で「名前＝公演名」と読めなかった
    #   ・言葉は「名前＝公演名」の時だけ（劇団ショーマンシップ のような名前を巻き込まない）
    #   ・末尾の括弧は「(笑)」の時だけ外す（「長富彩（p）」の楽器・「Q.I.S. (北澤ゆうほ)」のメンバー・「(愛知)」の土地・
    #     「葵トリオ (ピアノ三重奏)」の説明は名前のうち＝11/29 に広く取って3件を読み違えた）
    nm = (e.get('name') or '').strip()
    if a == nm and re.search(r'フェス|ショウ|ショー|FES|Fes', a):
        return True
    m2 = re.match(r'^(.*?)\s*[（(]笑[)）]\s*$', nm)
    if m2 and a == m2.group(1).strip():
        return True
    # 🆕2026-12-03（抜き打ち 55461 茂山狂言会）＝出演者の欄が「同じ催しの別の回の公演名」（「…茂山狂言会 みんなで楽しく狂言会」⇔ 公演名「…お豆腐狂言会」）
    #   ＝公演名と頭が10字以上同じで、そこから先が分かれ、分かれた先に公演の言葉がある時（「hozzy&田中ユウイチ(藍坊主)」のような名前＋説明は巻き込まない）
    k = 0
    while k < min(len(a), len(nm)) and a[k] == nm[k]:
        k += 1
    if k >= 10 and k < len(a) and k < len(nm) and \
            re.search(r'TOUR|LIVE|ライブ|ライヴ|公演|上映|入場券|EDITION|イベント|ファイナリスト|狂言会|落語会|コンサート|vol\.|Vol\.', a[k:]):
        return True
    return bool(ARTIST_TITLE.search(a))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    today = datetime.date.today().isoformat()
    s = io.open(ROOT + 'index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    if '--ids' in sys.argv:
        ids = {int(x) for x in sys.argv[sys.argv.index('--ids') + 1].split(',')}
        E = [e for e in E if e['id'] in ids]
    A, B, C, D, F, G, H, I, K, L, M, N, M_old = [], [], [], [], [], [], [], [], [], [], [], [], 0
    O, O_old, O_cannot = [], 0, []
    import fill_venue_from_slots as FVS
    try:
        VENUE_OK = set(json.load(io.open(ROOT + 'tools/venue_ok.json', encoding='utf-8')))
    except FileNotFoundError:
        VENUE_OK = set()
    # 🆕2026-11-04 抜き打ち13件（tmp/x1104/spot/rootcause.md）から足した網＝**どれも件数を出すだけ・push を止めない**
    NX, P, H2, R, R_old, S1, S2, S3, T = [], [], [], [], 0, [], [], [], []
    OK = _artist_ok()
    # 🆕2026-11-05 会期と枠のずれを売り場で確かめて「間違いではない」と決めた id（深夜公演の日付の数え方など）＝P で鳴らさない
    try:
        SPAN_OK = set(json.load(io.open(ROOT + 'tools/span_ok.json', encoding='utf-8')))
    except FileNotFoundError:
        SPAN_OK = set()
    for e in E:
        _fut = (e.get('date') or '') >= today
        if _fut:
            # P 会期（dateLabel）の期間の外に、まだ出ている枠の公演日がある（5162 山本彩＝枠は 1/14〜2/10 なのに会期は 2/6 福岡だけ）
            #   ＝足し込み・ヒールで枠は増えたが会期・会場は誰も伸ばさない。組み立ての書き方（YYYY年M月D日(曜)〜…）の会期だけ見る
            _dl = re.match(r'(\d{4})年(\d{1,2})月(\d{1,2})日\([^)]\)(?:〜(\d{4})年(\d{1,2})月(\d{1,2})日\([^)]\))?(?:\s|$)', e.get('dateLabel') or '')
            if _dl and str(e['id']) not in SPAN_OK:
                lo = '%s-%02d-%02d' % (_dl.group(1), int(_dl.group(2)), int(_dl.group(3)))
                hi = ('%s-%02d-%02d' % (_dl.group(4), int(_dl.group(5)), int(_dl.group(6)))) if _dl.group(4) else lo
                for t in e.get('tickets') or []:
                    if not (t.get('soldout') or t.get('saleUntilSoldOut') or (t.get('date') or '') >= today):
                        continue
                    sp_ = slot_span(t, lo, hi)
                    if not sp_:
                        continue
                    d1, d2 = sp_
                    if d2 < today:
                        continue   # もう終わった公演の枠（売り切れの印で残っているもの）は会期に関係しない
                    if d1 < lo or d2 > hi:
                        P.append((e, lo, hi, d1, d2))
                        break
            # H2 ぴあの発売前の単日形（startDate＝date）が発売日を過ぎても締切が付かず隠れている（heal_stale_deadlines の取り残し）
            #   H は date≧今日 の枠しか見ない＝この型は見ていなかった（43028 ガウディ展の 11/18 発売枠が、取り直しに失敗すると 11/19 にこうなる）
            for t in e.get('tickets') or []:
                u = t.get('url') or (e.get('links') or {}).get('pia') or ''
                if ('pia.jp' in u and t.get('startDate') and t['startDate'] == t.get('date') and t['date'] < today
                        and not t.get('soldout') and not t.get('saleUntilSoldOut')):
                    H2.append((e, t.get('type') or ''))
            # R 名前に「フェス」「FES」があるのに fes の札が無い（41873 変態植物倶楽部FES）＝[[feedback_fes_definition]] ①
            if FES_NAME.search(unicodedata.normalize('NFKC', e.get('name') or '')):
                g = {e.get('genre'), e.get('_genre')} | set(e.get('extraGenres') or []) | set(e.get('_extraGenres') or [])
                if 'fes' not in g:
                    if e.get('genre') == 'new':
                        R.append(e)
                    else:
                        R_old += 1
            # S e+ の links.eplus の公演番号がどの枠の url にも無い（21218＝配信のページを指していた）／同じ公演に別の公演番号の枠が2つ
            #   （21218＝e+ が公演ページを作り直し、404 の古い枠と新しい枠が並んだ）
            _ep = [(t, re.search(r'eplus\.jp/sf/detail/(\d+)', t.get('url') or '')) for t in e.get('tickets') or []]
            _ep = [(t, m_.group(1)) for t, m_ in _ep if m_ and (t.get('soldout') or (t.get('date') or '') >= today)]
            # 🆕2026-11-05 画面に売り場ボタンが出るのは受付の飛び先が1つのカードだけ（index.html multiTicketUrl）＝その型だけ数えて push を止める
            _one = len({t.get('url') for t in e.get('tickets') or [] if t.get('url')}) == 1
            if _ep:
                _le = re.search(r'eplus\.jp/sf/detail/(\d+)', (e.get('links') or {}).get('eplus') or '')
                if _le and _le.group(1) not in {b for _, b in _ep} and _one:
                    S1.append(e)
                _by = {}
                for t, b in _ep:
                    _pk = re.search(r'（([^（）]*公演)）', t.get('type') or '')
                    if _pk:
                        _by.setdefault(_pk.group(1), set()).add(b)
                if any(len(v) >= 2 for v in _by.values()):
                    S2.append(e)
            # S3 ぴあ links.pia の公演番号（eventCd）に枠が1つも無い（売り切れの印の枠も無い）＝5162 山本彩の福岡 2/6（予定枚数終了なのに枠ごと消えていた）
            #   組み立ては買える行しか枠にしない＝発売日に売り切れた回は印を付ける前にヒールで落ちる型。枠に url がある（複数ページの）件だけ見る
            _lp = re.search(r'eventCd=(\w+)', (e.get('links') or {}).get('pia') or '')
            # 🆕11/5 まだ出ている受付だけで比べる（tools/fix_links.py と同じ物差し・受付が全部終わったカードのボタンは今のままでよい）
            _tc = {m_.group(1) for t in e.get('tickets') or [] for m_ in [re.search(r'pia\.jp/.*eventCd=(\w+)', t.get('url') or '')]
                   if m_ and (t.get('soldout') or t.get('saleUntilSoldOut') or (t.get('date') or '') >= today)}
            if _lp and _tc and _lp.group(1) not in _tc and _one:
                S3.append(e)
            # T 出演者の欄に「ゲスト:」「MC:」の札が残っている（FANY 41060）
            if re.search(r'(^|／)\s*(ゲスト|MC|ＭＣ|司会)\s*[:：]', e.get('artist') or ''):
                T.append(e)
        # M は新着プール（genre:new）だけ止める＝これから振り分ける分。既存は件数だけ（10/27〜10/28 に取り直す計画）
        if (e.get('date') or '') >= today and artist_looks_like_title(e, OK):
            if e.get('genre') == 'new':
                M.append(e)
            else:
                M_old += 1
        # D 公演名・出演者が途中で切れている（FANY の一覧は長い名前を「・・・」で切る＝19789）
        for k in ('name', 'artist'):
            if re.search(r'(・・・|…)\s*$', e.get(k) or '') and (e.get('links') or {}).get('fany'):
                D.append((e, k))
        # F 会場が決まっていない言葉のまま（livePocket「設定中」＝31526）
        if re.fullmatch(r'\s*(設定中|調整中)\s*', e.get('venue') or ''):
            F.append(e)
        # G 全角数字が名前・券種に残っている（[[feedback_newpool_fullwidth_halfwidth]]・18817「１３時３０分」）
        # （全角数字は売り場自身の表記＝FANY「１３時３０分」。直しても毎日の見直しで売り場の表記に戻る＝番人には入れない）
        # H 発売日を過ぎたのに締切が無い枠（「M/D HH:MM発売」で止まっている＝ヒール漏れ・29203）
        for t in e.get('tickets') or []:
            ty = t.get('type') or ''
            # K 🆕2026-10-26 券種名の頭に部の時刻（「2部/16:00-」）があるのに、括弧に別の時刻（1部の開演）＝39500 ペルピンズ
            mk = re.search(r'^\s*第?\s*[0-9０-９①-⑨]+\s*部\s*[/／｜|《(（\s]*(\d{1,2}:\d{2})', ty)
            mp = mk and re.search(r'（[^（）]*?\d{1,2}/\d{1,2}\s+(\d{1,2}:\d{2})(?:公演|開演)）', ty)
            if mp and mp.group(1).lstrip('0') != mk.group(1).lstrip('0') and (t.get('date') or '') >= today:
                K.append((e, ty))
            if (re.search(r'\d{1,2}/\d{1,2}\s*\d{1,2}:\d{2}発売$', ty) and not t.get('soldout')
                    and t.get('startDate') and t['startDate'] < today and (t.get('date') or '') >= today):
                H.append((e, ty))
        # I 🆕2026-10-26 名前の頭に出演者名が2回続く（33528「ONSENSE ONSENSE 1st…」・5993 ヤミテラ＝e+ の組み立てが
        #   出演者名と公演名をつないだ）。「YONA YONA」「MANZAI MANZAI」のような元々の名前は出演者名と一致しないので鳴らない
        # L 🆕2026-10-26 枠の括弧に県が無いのに、エントリの県は1つに分かっている（16678 crotchet・648枠）
        #   ＝ヒールで作り直すと消える型。直す道具＝tools/fill_slot_pref.py --apply（ヒールのあと・push 前）
        if (e.get('date') or '') >= today and FSP.missing(e):
            L.append(e)
        # N 🆕2026-10-26 まだ買える枠の括弧の県がエントリの県に入っていない（41475 SALSATION 県=福岡・大阪・枠は東京・広島・埼玉にも
        #   ＝ヒールで後から足された会場・142件）。直す道具＝tools/fill_entry_pref.py --apply（ヒールのあと・push 前）
        if (e.get('date') or '') >= today and FEP.need(e, today, first_only=True):
            N.append(e)
        # N+ 🆕2026-11-04 抜き打ち 5162（tmp/x1104/spot/rootcause.md）＝括弧の2つ目以降の県（「埼玉・東京」の東京）を見ていなかった。
        #   fill_entry_pref は 11/4 から全部足す。番人は件数だけ（既存 8件で push を止めない）
        elif (e.get('date') or '') >= today and FEP.need(e, today):
            NX.append(e)
        # O 🆕2026-11-02 抜き打ち 24203（tmp/x1102/spot/rootcause.md C）＝県が2つ以上なのに会場が1つ
        #   ＝後から足された会場が venue に入らない（ヒールは tickets だけ）。新着は振り分けで止める・既存は件数だけ（141件・会場を足す道具を作る）
        #   🆕2026-11-17 抜き打ちの続き（TikTok 説明文の独立FC）27277 早見優ほか＝秋田の受付があるのに会場・会期は福岡だけ。
        #   「既存は件数だけ」で 121件たまっていた＝止める側へ。直す道具＝tools/fill_venue_from_slots.py --apply（ぴあ・e+ の受付ページから会場を読む）。
        #   会場が本当に1つ（終わった公演の県が残っているだけ）と確かめた id は tools/venue_ok.json＝鳴らさない。
        #   ぴあ・e+ の受付が無いカード（FANY・TIGET など）は道具で読めない＝O- に id を全部出す（件数だけにしない）
        if ((e.get('date') or '') >= today and '・' in (e.get('prefecture') or '')
                and '／' not in (e.get('venue') or '') and not (e.get('venue') or '').startswith('全国ツアー')
                and str(e['id']) not in VENUE_OK):
            if e.get('genre') == 'new' or FVS.live_urls(e):
                O.append(e)
            else:
                O_old += 1
                O_cannot.append(e['id'])
        a0 = (e.get('artist') or '').split('／')[0].strip()
        if len(a0) >= 2 and (e.get('name') or '').startswith(a0 + ' ' + a0):
            I.append(e)
        nm = (e.get('artist') or '') + ' ' + (e.get('name') or '')
        if re.search(r'https?://|www\.|\.(jp|com|net)/', nm):
            A.append(e)
        v = e.get('venue') or ''
        prefs = {m.group(1) for t in e.get('tickets') or [] for m in [re.search(r'（([^（）\s]+?)\s', t.get('type') or '')] if m}
        if (e.get('prefecture') == '全国' and prefs and prefs <= {'全国'} and e['id'] not in B_OK
                and not re.search(r'STREAM|配信|上映劇場|SPWN|WEB|docomo|Zaiko Live|★', v + (e.get('name') or '') + (e.get('dateLabel') or ''))):
            B.append(e)
        last = None
        for t in e.get('tickets') or []:
            mm = PAT.search(t.get('type') or '')
            if not mm:
                continue
            if mm.group(5):
                y = 2027 if (mm.group(4) or mm.group(1)) else 2026
                d = '%d-%02d-%02d' % (y, int(mm.group(5)), int(mm.group(6)))
            else:
                d = '%d-%02d-%02d' % (2027 if mm.group(1) else 2026, int(mm.group(2)), int(mm.group(3)))
            last = max(last or d, d)
        if last and last >= today and e.get('date') and e['date'] < last:
            C.append((e, last))
    # U 🆕2026-11-26 抜き打ち（会期の行の県を数えた時に見つけた）72 劇団四季『アナと雪の女王』東京 に、名古屋「オペラ座の怪人」の受付5本
    #   （eventCd 2604198 ほか・同じ枠は 4625 にもある）＝アナ雪のカードから別の公演の受付に飛ぶ。4521 yama に YAMATO String Quartet の枠も
    #   ＝同じぴあの公演番号（eventCd）の枠が、名前の頭の違う2枚以上のカードにある。共演（岩崎宏美／岩崎良美）は売り場を見て tools/dupcd_ok.json に
    #   「eventCd」を書いた分だけ鳴らさない。--ids の時は見ない（全件で比べる網）
    U = []
    if '--ids' not in sys.argv:
        try:
            DUP_OK = set(json.load(io.open(ROOT + 'tools/dupcd_ok.json', encoding='utf-8')))
        except FileNotFoundError:
            DUP_OK = set()
        def _nk(n):
            n = unicodedata.normalize('NFKC', n or '')
            return re.sub(r'[\s「」『』【】\[\]（）()<>＜＞!！・／/、。,.:：\-‐–—~〜～"\'“”]', '', n)[:8]
        _by = {}
        for e in E:
            if (e.get('date') or '') < today:
                continue
            for t in e.get('tickets') or []:
                if not (t.get('soldout') or (t.get('date') or '') >= today):
                    continue
                m_ = re.search(r'pia\.jp/.*eventCd=(\w+)', t.get('url') or '')
                if m_:
                    _by.setdefault(m_.group(1), {})[e['id']] = e
        for cd, es in _by.items():
            if len(es) >= 2 and cd not in DUP_OK and len({_nk(x.get('name')) for x in es.values()}) >= 2:
                U.append((cd, sorted(es)))
    print(f'=== gate_fields (today={today}) 対象{len(E)}件 ===')
    for cd, ids in U:
        print(f'  U eventCd={cd} の枠が名前の違うカードにある＝別の公演の受付が混ざった（共演なら tools/dupcd_ok.json へ）: {ids}')
    for e in A:
        print(f'  A id{e["id"]} 名前の欄にURL: {(e.get("artist") or "")[:60]}')
    for e in B:
        print(f'  B id{e["id"]} 会場1つで県が全国: {(e.get("name") or "")[:30]} ｜{(e.get("venue") or "")[:30]}')
    for e, last in C:
        print(f'  C id{e["id"]} date={e["date"]} < 最後の公演 {last}: {(e.get("name") or "")[:30]}')
    for e, k in D:
        print(f'  D id{e["id"]} {k}が途中で切れている: {(e.get(k) or "")[:60]}')
    for e in F:
        print(f'  F id{e["id"]} 会場が「{e.get("venue")}」のまま: {(e.get("name") or "")[:30]}')
    for e in G:
        print(f'  G id{e["id"]} 全角数字: {(e.get("name") or "")[:40]}')
    for e, ty in H:
        print(f'  H id{e["id"]} 発売日を過ぎたのに締切なし: {ty[:60]} ｜{(e.get("name") or "")[:24]}')
    for e in I:
        print(f'  I id{e["id"]} 名前の頭が出演者名の二重: {(e.get("name") or "")[:50]}')
    for e, ty in K:
        print(f'  K id{e["id"]} 部の時刻と括弧の時刻が違う: {ty[:60]}')
    for e in L[:30]:
        print(f'  L id{e["id"]} 枠の括弧に県が無い（県={e.get("prefecture")}）＝fill_slot_pref --apply: {(e.get("name") or "")[:30]}')
    for e in N[:30]:
        print(f'  N id{e["id"]} 枠の県がエントリの県に無い（県={e.get("prefecture")}・足す={"・".join(FEP.need(e, today))}）＝fill_entry_pref --apply: {(e.get("name") or "")[:30]}')
    for e in M:
        print(f'  M id{e["id"]} 出演者の欄が公演名のまま（新着）: {(e.get("artist") or "")[:50]}')
    for e in O[:40]:
        print(f'  O id{e["id"]} 県が2つ以上なのに会場が1つ（県={e.get("prefecture")}）＝fill_venue_from_slots --ids で会場を足す: {(e.get("venue") or "")[:30]} ｜{(e.get("name") or "")[:30]}')
    if O_cannot:
        print(f'  O- 県が2つ以上なのに会場が1つ・ぴあ/e+ の受付が無く道具で読めない {len(O_cannot)}件（売り場を見て手で直すか venue_ok へ）: {",".join(map(str, O_cannot))}')
    for e in R:
        print(f'  R id{e["id"]} 名前にフェス/FES なのに fes の札が無い（新着・振り分けで fes を足す）: {(e.get("name") or "")[:40]}')
    for e, lo, hi, d1, d2 in P[:10]:
        print(f'  P id{e["id"]} 会期 {lo}〜{hi} の外に枠の公演日 {d1}〜{d2}＝tools/fill_entry_span.py --ids で会期・会場・県を足す: {(e.get("name") or "")[:24]}')
    for e, ty in H2[:10]:
        print(f'  H2 id{e["id"]} 発売日を過ぎて締切が付かず隠れている＝heal_stale_deadlines --ids: {ty[:50]}')
    print(f'=== 🆕11/4 件数だけ（止めない）: N+ 括弧の2つ目以降の県 {len(NX)} / P 会期の外に枠 {len(P)} / H2 隠れたぴあ枠 {len(H2)} / '
          f'R 名前にフェスで fes なし 新着 {len(R)}・既存 {R_old} / S1 links.eplus がどの枠にも無い {len(S1)} / '
          f'S2 e+ 同じ公演に別番号の枠 {len(S2)} / S3 links.pia の公演に枠なし {len(S3)} / T 出演者に「ゲスト:」札 {len(T)} ===')
    print(f'=== 集計: A {len(A)} / B {len(B)} / C {len(C)} / D {len(D)} / F {len(F)} / G {len(G)} / H {len(H)} / I {len(I)} / K {len(K)} / L {len(L)} / N {len(N)} / M {len(M)}（既存 {M_old}・止めない） / O {len(O)}（既存 {O_old}・止めない） ===')
    # M は振り分けの番人（--assign の時だけ止める）＝新着タブには載ったまま、振り分けでその件だけプールに残す
    #   （push を止めると既存の 4,914 件と釣り合わない。振り分けの道具は artist_looks_like_title で1件ずつ残す）
    # 🆕2026-11-05 P（会期の外に枠）を止める側へ＝11/4 に足したが「件数だけ」で199件を放っていた
    #   （抜き打ち 31897 海宝直人＝カードは 1/4〜1/5・一般発売は 12/19〜1/5／すちこ「こんな間違いがあるゲートは信用できない」）。
    #   直す道具＝tools/fill_span_from_slots.py --apply（売り場を叩かず、枠に書いた公演日で会期を伸ばすだけ・prepush で毎回）
    if P:
        print(f'  🚨P {len(P)}件＝python tools/fill_span_from_slots.py --apply で会期を伸ばしてから')
    # 🆕2026-11-05 S1・S3（ボタンが別の公演のページ）も止める側へ＝直す道具 tmp/x1105/fix_links.py（tools へ移す）
    if S1 or S3:
        print(f'  🚨S1 {len(S1)}・S3 {len(S3)}件＝カードの売り場ボタンが受付と別の公演のページ＝python tools/fix_links.py --apply')
    # 🆕2026-11-17 O（県が2つ以上なのに会場が1つ）も止める側へ＝新着は振り分けで・既存はぴあ/e+ の受付があれば push を止める
    _O_stop = [e for e in O if e.get('genre') != 'new']
    if _O_stop:
        print(f'  🚨O {len(_O_stop)}件＝python tools/fill_venue_from_slots.py --apply --lock tmp/x1112/index.lock で会場を足してから')
    # 🆕2026-11-26 U（別の公演の受付が混ざった）・Q（会期の行の県の抜け＝tools/fill_label_pref.py --apply が prepush で直す）も止める側
    import fill_label_pref as FLP
    Q = [e for e in E if (e.get('date') or '') >= today and FLP.new_label(e, today)]
    for e in Q[:20]:
        print(f'  Q id{e["id"]} 会期の行の県に、これからの公演の県が無い＝tools/fill_label_pref.py --apply: {(e.get("dateLabel") or "")[:60]}')
    print(f'=== 🆕11/26: U 別の公演の受付が混ざった {len(U)} / Q 会期の行の県の抜け {len(Q)} ===')
    # V 🆕2026-11-28 抜き打ち 4362・4332・53835・3542（tmp/x1128/spot）＝「全国ツアー（A／B…）」の欄に、売っている枠の県の会場が1つも無い
    #   ＝ヒールで後から足された会場が欄に入らない（O は会場1つの型だけ・全カードで 98件たまっていた）。
    #   直す道具＝tools/fill_venue_from_slots.py --apply --lock（抜けた県の受付ページから会場を読んで欄の後ろに足す）。
    #   道具で読める分（ぴあ eventCd・e+ detail の受付がある）は push を止める・読めない分は V- に id を全部出す（件数だけにしない）
    _vp = FVS.venue_pref_map(E)
    _vcan = FVS.load_vcan()   # 道具が受付ページを読んでも、その県の会場が出てこなかった（id → 県）
    V, V_cannot = [], []
    for e in E:
        if e.get('genre') == 'new' or str(e['id']) in VENUE_OK:
            continue
        miss = FVS.v_missing(e, _vp, today)
        if miss:
            tried = set(_vcan.get(str(e['id'])) or []) >= set(miss)
            (V if FVS.v_urls(e, miss) and not tried else V_cannot).append((e, miss))
    for e, miss in V[:30]:
        print(f'  V id{e["id"]} 会場の欄に {"・".join(miss)} の会場が無い＝fill_venue_from_slots --apply: {(e.get("name") or "")[:30]}')
    if V_cannot:
        print(f'  V- 会場の欄に売っている県の会場が無い・ぴあ/e+ の受付が無く道具で読めない {len(V_cannot)}件（売り場を見て手で直すか venue_ok へ）: {",".join(str(e["id"]) for e, _ in V_cannot)}')
    print(f'=== 🆕11/28: V 会場の欄に売っている県の会場が無い {len(V)}（道具で読めない {len(V_cannot)}） ===')
    sys.exit(1 if (A or B or C or D or F or H or I or K or L or N or P or S1 or S3 or U or Q or V or _O_stop or ((M or O) and '--assign' in sys.argv)) else 0)


if __name__ == '__main__':
    main()
