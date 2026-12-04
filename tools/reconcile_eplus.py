#!/usr/bin/env python3
"""e+チケットを各公演の専用-P頁のJSON-LD(真値)と機械照合するQCゲート。

「日付・県は絶対に間違えない」を保証する。各e+チケットの t['url'](-P頁)を独立fetchし、
その頁の単一LD(公演日/時刻/会場/県)＝真値と突合。1件でもFAILなら exit 1（投入/pushブロック）。
文字列はすべてブール/日付で比較する＝端末の文字化けに一切依存しない（[[feedback_no_mojibake_japanese_read]]）。

使い方:
  python tools/reconcile_eplus.py --new         # genre:"new" だけ
  python tools/reconcile_eplus.py --ids 3047,3052
  python tools/reconcile_eplus.py --all         # e+ URLを持つ全エントリ(重い)
  python tools/reconcile_eplus.py --third       # 🆕登録済みを id で3組・今日の組だけ（毎日回して3日で一周）

チェック: (a)締切<=公演日 (b)窓一致 (c)死枠(予定枚数終了/受付終了) (d)県一致
          (e)発売前なのに将来窓なし (f)公演日一致 (g)LD粒度==1 (h)同日複数公演の時刻一致
"""
import json, re, sys, datetime, html as H
sys.path.insert(0, 'tools')
from eplus_harvest import fetch, parse_ld
from eplus_fill_performers import performers as _performers   # 🆕12/1 (p) 出演欄
import unicodedata


_ROLE_ONLY = re.compile(r'(ピアノ|ヴァイオリン|バイオリン|ヴィオラ|ビオラ|チェロ|コントラバス|ベース|ドラムス?|ギター|フルート|クラリネット|オーボエ|ファゴット|ホルン|トランペット|トロンボーン|サックス(フォン)?|パーカッション|打楽器|ハープ|オルガン|チェンバロ|鍵盤|声楽|ソプラノ|メゾ・?ソプラノ|アルト|テノール|バリトン|バス|指揮|作曲|編曲|語り|朗読|歌|ボーカル|ヴォーカル|司会|MC|ゲスト|演奏|管弦楽|合唱|共演|独奏|伴奏)'
                        r'([・/／](ピアノ|ヴァイオリン|バイオリン|ヴィオラ|チェロ|ギター|フルート|歌|ボーカル|作曲|編曲|指揮))*')


def _cast_key(s):
    """名前の比べ方（reconcile_pia と同じ）＝空白・中黒・括弧の中を落とし、全角半角をそろえる"""
    return re.sub(r'[\s　・･\.。/／&＆\-‐ー〜~]|\([^()]*\)|（[^（）]*）', '', unicodedata.normalize('NFKC', s or '')).lower()

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

TODAY = datetime.date.today()

def load():
    h = open('index.html', encoding='utf-8').read()
    m = re.search(r'(?:const|var)\s+EVENTS\s*=\s*(\[.*?\]);', h, re.S) or re.search(r'events\s*=\s*(\[.*?\]);', h, re.S)
    return json.loads(m.group(1))

_PERIOD = re.compile(r'受付期間:(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)(\d{1,2}):(\d{2})～(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)(\d{1,2}):(\d{2})')
_DEAD = ('予定枚数終了', '受付終了', '販売終了', '完売', '受付は終了')

def parse_blocks(html):
    """各 <section class="block-ticket"> → {sd,ed,et,status}。status=open/before/ended/unknown"""
    out = []
    for s in re.split(r'(?=<section class="block-ticket">)', html):
        if not s.startswith('<section class="block-ticket">'):
            continue
        body = s.split('</section>', 1)[0]
        txt = re.sub(r'<[^>]+>', ' ', H.unescape(body))
        m = _PERIOD.search(re.sub(r'\s+', ' ', txt))
        if not m:
            continue
        g = m.groups()
        sd = datetime.date(int(g[0]), int(g[1]), int(g[2]))
        ed = datetime.date(int(g[5]), int(g[6]), int(g[7]))
        span = re.search(r'<span class="ticket-status__item[^"]*">([^<]+)</span>', body)
        stxt = span.group(1) if span else ''
        if any(w in stxt for w in _DEAD):
            status = 'ended'
        elif '受付中' in stxt:
            status = 'open'
        elif '受付前' in stxt:
            status = 'before'
        else:
            status = 'unknown'
        # 🆕2026-11-25 抜き打ち 6260＝受付名も持つ（fix_eplus_fails.blocks と同じ作り）＝n-受付名ズレ に使う
        hd = re.search(r'block-ticket__header[^>]*>(.*?)</header>', body, re.S)
        ht = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', H.unescape(hd.group(1) if hd else body)))
        label = re.sub(r'受付期間.*', '', ht).strip()
        label = re.sub(r'[★☆◇◆■◎●▲△▼▽※]', '', label)
        label = re.sub(r'(先着|抽選)\s*(先着|抽選)', r'\1', label)
        label = re.sub(r'\s+', '', label)
        out.append({'sd': sd, 'ed': ed, 'st': f'{int(g[3])}:{g[4]}', 'et': f'{int(g[8])}:{g[9]}', 'status': status, 'label': label})
    return out

def label_differs(ty, label):
    """カードの受付名（公演の括弧より前）と実ページの窓の受付名が、包む・包まれるのどちらでもない"""
    import unicodedata
    k = lambda x: re.sub(r'[\s　★☆]', '', unicodedata.normalize('NFKC', x or ''))
    m = list(re.finditer(r'（[^（）]*公演）', ty or ''))
    if not m or not label:
        return False
    old = k((ty or '')[:m[-1].start()])
    new = k(label)
    return bool(old) and new not in old and old not in new

def norm_pref(p):
    # 「京都府」→「京都」だが、短縮形「京都」に適用すると末尾「都」を削って「京」に化ける
    # （2026-07-24 真田ナオキ京都公演でe+ゲートが誤FAIL）。除去後1文字なら元を返す＝全県2文字以上。
    s = re.sub(r'[都道府県]$', '', (p or '').strip())
    return s if len(s) >= 2 else (p or '').strip()

def hm(s):
    """'18:00'/'9:00' → (18,0)/(9,0)。表記ゆれを吸収して時刻比較する。"""
    m = re.match(r'(\d{1,2}):(\d{2})', s or '')
    return (int(m.group(1)), int(m.group(2))) if m else None

def badge_deadline(ty):
    """type の（…公演）より後ろから締切/発売の時刻を取る。
    受付中「〜M/D HH:MM」→('close','HH:MM')／発売前「M/D HH:MM発売」→('sale','HH:MM')。無→None"""
    seg = re.sub(r'^.*[）)]', '', ty)
    m = re.search(r'〜\s*\d{1,2}/\d{1,2}(?:\s+(\d{1,2}:\d{2}))?', seg)
    if m:
        return ('close', m.group(1))
    m = re.search(r'\d{1,2}/\d{1,2}\s+(\d{1,2}:\d{2})\s*発売', seg)
    if m:
        return ('sale', m.group(1))
    return None

def parse_type(ty):
    """type '…（県 M/D [HH:MM]公演）…' → (pref, (M,D), 'HH:MM' or None)"""
    # 🚨2026-10-10修正：来年の公演は「（大阪府 R9年 2/13 12:00公演）」＝「R9年 」を挟めず読めていなかった
    #   （県・日付・時刻の照合が来年分だけ素通り／時刻ありでも h-時刻欠と誤報＝CHRONO TRIGGER・マツケンサンバ）
    m = re.search(r'[（(]\s*([^\s0-9（()]+?)\s+(?:R\d+年\s*)?(\d{1,2})/(\d{1,2})(?:\s+(\d{1,2}:\d{2}))?', ty)
    if not m:
        return (None, None, None)
    return (m.group(1), (int(m.group(2)), int(m.group(3))), m.group(4))

def eplus_tickets(e):
    for ti, t in enumerate(e.get('tickets') or []):
        u = t.get('url') or ''
        if 'eplus.jp/sf/detail/' in u:
            yield ti, t, u

def main():
    args = sys.argv[1:]
    evs = load()
    if '--ids' in args:
        ids = set(int(x) for x in args[args.index('--ids') + 1].split(','))
        targ = [e for e in evs if e.get('id') in ids]
    elif '--new' in args:
        targ = [e for e in evs if e.get('genre') == 'new']
    elif '--all' in args:
        targ = [e for e in evs if any(True for _ in eplus_tickets(e))]
    elif '--third' in args:
        # 🆕2026-10-16 ユーザー「全部にして」＝e+ も登録済みを3日で一周（id を3組・今日の組だけ）
        grp = TODAY.toordinal() % 3
        targ = [e for e in evs if any(True for _ in eplus_tickets(e)) and (e.get('id') or 0) % 3 == grp]
    else:
        print('対象を指定して: --new / --ids a,b / --all / --third'); return 2

    fails = []          # (id, ti, code, detail, url)
    cast_miss = []      # 🆕12/1 (p) 出演欄にあって登録に無い名前
    cache = {}
    gone404 = set()
    n_tk = 0
    for e in targ:
        # エントリ内の公演日ごとのチケット数（同日複数=昼夜検知）
        ld_dates = []
        rows = list(eplus_tickets(e))
        for ti, t, u in rows:
            n_tk += 1
            # 🚨2026-09-02追加：締切が過ぎた枠は index.html の表示ルールで画面に出ない。
            #   出ていない枠に「実頁に窓が無い」と鳴っても直しようがない（=ノイズ）。
            #   売り切れ/販売終了/売り切れまで販売は画面に出続けるので、ここでは外さない。
            _d = t.get('date') or ''
            if _d and _d < TODAY.isoformat() and not (t.get('soldout') or t.get('saleEnded')
                                          or t.get('saleUntilSoldOut')):
                # 🆕2026-11-05 抜き打ち 43724 秋山黄色（すちこ「こんな間違いがあるゲートは信用できない」）＝
                #   登録は「〜11/1 18:00」で 11/1 の --all は一致。そのあと e+ が受付を 11/5 18:00 まで延ばしたのに、
                #   締切の過ぎた枠はここで飛ばすので、11/2 から4日間「画面に出ない・照合もされない」まま買える枠が隠れていた。
                #   ＝公演がまだ先の枠は、実ページに今開いている窓があれば「締切延長」として鳴らす（同じページの別の枠が画面に出ていれば鳴らさない）
                _tp, _tmd, _ = parse_type(t.get('type', ''))
                _y = 2027 if re.search(r'R9年', t.get('type') or '') else TODAY.year
                _show = None
                if _tmd:
                    try:
                        _show = datetime.date(_y, _tmd[0], _tmd[1])
                    except ValueError:
                        _show = None
                _covered = any(x is not t and (x.get('url') or '') == u and ((x.get('date') or '') >= TODAY.isoformat()
                               or x.get('soldout') or x.get('saleEnded') or x.get('saleUntilSoldOut'))
                               for x in e.get('tickets') or [])
                if _show and _show >= TODAY and not _covered:
                    if u not in cache:
                        try:
                            cache[u] = fetch(u)
                        except Exception:
                            cache[u] = None
                    if cache.get(u):
                        _ow = [b for b in parse_blocks(cache[u]) if b['status'] == 'open' and b['sd'] <= TODAY <= b['ed']]
                        if _ow:
                            fails.append((e['id'], ti, 'b-締切延長', f"締切 {_d} で画面から消えているが実頁は受付中（〜{_ow[0]['ed']} {_ow[0]['et']}）", u))
                continue
            if u not in cache:
                try:
                    cache[u] = fetch(u)
                except Exception as ex:
                    cache[u] = None
                    # 🆕2026-11-04 抜き打ち 21218 山本達彦（tmp/x1104/spot/rootcause.md）＝e+ が公演ページを作り直し、古い枠の URL が 404。
                    #   503（混雑）と同じ「FETCH」に混ざってノイズ扱いされ、同じ回の新しい枠と二重のまま残った。404 は別の札で出す
                    if getattr(ex, 'code', None) == 404:
                        gone404.add(u)
            html = cache[u]
            if not html:
                if u in gone404:
                    _pk = re.search(r'（([^（）]*公演)）', t.get('type') or '')
                    _twin = [x.get('url') for x in e.get('tickets') or [] if x is not t and _pk
                             and _pk.group(0) in (x.get('type') or '') and 'eplus.jp' in (x.get('url') or '') and x.get('url') != u]
                    fails.append((e['id'], ti, 'FETCH-404', 'ページが無い（e+ が作り直した疑い）'
                                  + (f'・同じ回の別の枠あり＝二重 {_twin[0]}' if _twin else '・/sf/word/ で後継を探す'), u)); continue
                fails.append((e['id'], ti, 'FETCH', 'ページ取得失敗', u)); continue
            ld = parse_ld(html)
            if len(ld) != 1:
                fails.append((e['id'], ti, 'g-粒度', f'LD公演数={len(ld)}(≠1)', u)); continue
            L = ld[0]
            tp, tmd, ttime = parse_type(t.get('type', ''))
            # 配信(視聴券)は会場公演ではないので「同日複数公演＝昼夜」の集計(h)から外す
            if '配信' not in (t.get('type', '') or '') and '視聴券' not in (t.get('type', '') or ''):
                ld_dates.append((L['date'], u, L.get('venue') or '', L.get('time') or ''))
            # (f) 公演日
            if tmd and L['date']:
                lm, ld_ = int(L['date'][5:7]), int(L['date'][8:10])
                if (lm, ld_) != tmd:
                    fails.append((e['id'], ti, 'f-公演日', f'type={tmd[0]}/{tmd[1]} != LD={lm}/{ld_}', u))
            # (d) 県
            if tp is not None and L['pref']:
                if norm_pref(tp) != norm_pref(L['pref']):
                    fails.append((e['id'], ti, 'd-県', f'type_pref!=LD_pref (LD={L["pref"]})', u))
            # (a) 締切<=公演日。配信(視聴券)はアーカイブ期間まで売るので公演日を越えて正常。
            _ty = t.get('type', '') or ''
            # 🆕11/20 54257 Hello Kitty展・54258 Sanrio＝「期間中有効」の券は LD の公演日が会期の初日だけ＝ページの「初日～最終日 期間中有効」の最終日と比べる
            _kend = None
            if '期間中有効' in (html or ''):
                _txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html))
                _km = re.search(r'(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)\s*～\s*(\d{4})/(\d{1,2})/(\d{1,2})\([^)]*\)\s*期間中有効', _txt)
                if _km:
                    _kend = '%s-%02d-%02d' % (_km.group(4), int(_km.group(5)), int(_km.group(6)))
            if t.get('date') and L['date'] and t['date'] > L['date'] and not (_kend and t['date'] <= _kend) \
                    and '配信' not in _ty and '視聴券' not in _ty and 'Streaming' not in _ty \
                    and 'アーカイブあり' not in (html or '') and 'Streaming' not in (L.get('venue') or ''):
                # 11/17 「先着Streaming+受付」も配信／🆕11/18 55765 宮廷音楽＝券種は「先着 一般発売」のまま Streaming+ のページ（アーカイブあり〜12/1）＝ページ側で配信を見る
                fails.append((e['id'], ti, 'a-締切>公演日', f"締切{t['date']} > 公演{L['date']}", u))
            # 窓＝実ページの窓を真値とし、storedを日付+時刻で比較する
            #   (Fable第4分析：一致窓を"探す"のでなく現在窓と"比較"＝表示ズレを必ず検出)
            blocks = parse_blocks(html)
            # 「予定枚数終了」「販売終了」でマーク済みの枠は、窓が閉じているのが正常な状態
            # （消さずに出し続ける方針＝feedback_soldout_keep_visible）。窓照合から外す。
            # ただし逆向きは見る＝実頁に今日買える窓があるのに売切表示なら嘘なので FAIL。
            if t.get('soldout') or t.get('saleEnded'):
                _open_now = [b for b in blocks if b['status'] == 'open' and b['sd'] <= TODAY <= b['ed']]
                if _open_now:
                    fails.append((e['id'], ti, 's-売切表示ズレ', '売切/販売終了の表示だが実頁は受付中', u))
                continue
            sd = t.get('startDate')
            bdl = badge_deadline(t.get('type', ''))
            if sd:   # 発売前（発売日sdで自分の窓を特定・同頁に複数before窓ありうる＝プレオーダー+一般）
                same = [b for b in blocks if b['sd'].isoformat() == sd]
                openw = [b for b in blocks if b['status'] == 'open' and b['sd'] <= TODAY <= b['ed']]
                if not same:
                    if openw:
                        fails.append((e['id'], ti, 'b-発売前化', f'発売前登録(sd={sd})だが実頁は受付中(sd一致before窓なし)', u))
                    else:
                        fails.append((e['id'], ti, 'b-発売日ズレ', f'発売日{sd}のbefore窓が実頁に無い', u))
                elif all(b['status'] == 'ended' for b in same):
                    fails.append((e['id'], ti, 'c-死枠', f'発売日{sd}の窓が受付終了/予定枚数終了', u))
                else:
                    # 🚨2026-09-02追加：同じ発売日で窓が複数ある型がある。
                    #   id6067 二見颯一&青山新の配信頁＝「【動画配信】〜11/22 16:00」と
                    #   「【動画配信】【アーカイブ】〜11/28 22:00」が同じ 9/14 11:00 発売。
                    #   same[0] 決め打ちだと後者を必ず「締切ズレ」と誤報した。
                    #   登録の締切と一致する窓があればそれが自分の窓。
                    #   どの窓とも一致しなければ従来どおり FAIL（表示ズレは必ず検出する）。
                    _m = [b for b in same if b['ed'].isoformat() == (t.get('date') or '')]
                    W = _m[0] if _m else same[0]
                    if t.get('date') and t['date'] != W['ed'].isoformat():
                        eds = ','.join(b['ed'].isoformat() for b in same)
                        fails.append((e['id'], ti, 'b-締切ズレ', f"date {t['date']} != 実 [{eds}]", u))
                    if bdl and bdl[0] == 'sale' and bdl[1] and hm(bdl[1]) != hm(W['st']):
                        fails.append((e['id'], ti, 'b-発売時刻ズレ', f"badge発売 {bdl[1]} != 実 {W['st']}", u))
            else:    # 受付中（open窓＝真値。storedのedがopen窓と一致するか＋締切時刻を照合）
                openw = [b for b in blocks if b['status'] == 'open' and b['sd'] <= TODAY <= b['ed']]
                if not openw:
                    beforew = [b for b in blocks if b['status'] == 'before' and b['ed'] >= TODAY]
                    if beforew:
                        # 受付中登録だが実頁は「これから発売」＝死枠でなく発売前化(救済＝startDate付与)
                        fails.append((e['id'], ti, 'b-発売前化', '受付中登録だが実頁は発売前(今後開く窓あり)', u))
                    else:
                        fails.append((e['id'], ti, 'c-死枠', '受付中だが実頁にopen/before窓なし(全窓終了)', u))
                else:
                    match = [b for b in openw if b['ed'].isoformat() == (t.get('date') or '')]
                    if match:
                        W = match[0]
                        if bdl and bdl[0] == 'close' and bdl[1] and hm(bdl[1]) != hm(W['et']):
                            fails.append((e['id'], ti, 'b-締切時刻ズレ', f"badge締切 {bdl[1]} != 実 {W['et']}", u))
                        # 🆕2026-11-25 抜き打ち 6260 プピリットパロ＝締切は一般発売の窓と一致・名前だけ 9/23 に終わった「抽選四次先行受付」
                        #   （締切延長で窓を合わせたとき受付名を残した）＝日付だけ比べていたので鳴らなかった
                        if label_differs(t.get('type'), W.get('label')):
                            fails.append((e['id'], ti, 'n-受付名ズレ', f"受付名が実頁の窓（{W.get('label')} 〜{W['ed']}）と違う", u))
                    else:
                        eds = ','.join(b['ed'].isoformat() for b in openw)
                        fails.append((e['id'], ti, 'b-締切ズレ', f"date {t.get('date')} != open窓ed[{eds}]", u))
        # (h) 同日複数公演の時刻。「同日で別URL(別公演)が2つ以上」の時だけ＝
        #     同URL(同一公演の別券種)は昼夜ではないので時刻を要求しない
        #     🚨2026-09-02修正：「同日で別URLが2つ」だけだと、同じ公演のS席/A席が別URLに
        #     分かれている型（id5994 マキナ＝どちらも 10/11 18:00）まで「時刻を入れろ」と鳴った。
        #     時刻を入れるのは【同じ会場・同じ日に開演時刻が2種類以上ある】時だけ
        #     （feedback_same_day_show_time_badge「こういう場合だけ」）。
        #     🚨2026-10-10修正：時刻の無いLD（フェスの2日通し券など＝初日の日付だけ持つ）を
        #     「別の開演時刻」に数えていた。鯖江JAM・BLAZE UP NAGASAKI・CONTI-NeW・響都超特急で
        #     「10:30」と「空」の2種類＝同日複数公演と誤報（実際は1日1公演・組み立ては正しい）。
        #     数えるのは時刻のあるLDだけ（組み立て側 eplus_harvest.multi_time_dates と同じ線）。
        date_urls = {}
        for d, uu, vn, tm in ld_dates:
            if tm:
                date_urls.setdefault((d, vn), set()).add(tm)
        for ti, t, u in rows:
            if not cache.get(u):
                continue
            ld = parse_ld(cache[u])
            if len(ld) != 1:
                continue
            L = ld[0]
            _k = (L['date'], L.get('venue') or '')
            if len(date_urls.get(_k, set())) >= 2:   # 同じ会場・同じ日に開演時刻が2種類以上
                _, _, ttime = parse_type(t.get('type', ''))
                if L['time'] and ttime and ttime != L['time']:
                    fails.append((e['id'], ti, 'h-時刻', f'type時刻{ttime} != LD{L["time"]}', u))
                elif L['time'] and not ttime:
                    fails.append((e['id'], ti, 'h-時刻欠', f'同日複数公演だがバッジに時刻なし(LD={L["time"]})', u))
        # (m) 実頁にある受付中・受付前の窓が、登録のどの枠にも無い（取りこぼし）
        #   🆕2026-11-07 抜き打ち 36183 NETH PRIERE CAIN（10/15 登録・e+ が 10/30 にプレオーダー〜11/8 を足した）・
        #   30577 分島花音（京都の当日券価格 12/19 0:00〜）＝ここまでの照合は「登録した枠→実頁」の向きだけで、
        #   後から足された受付は --all でも1度も鳴らなかった。同じ URL の枠の 発売日(startDate)＝窓の始まり、
        #   または締切(date)＝窓の終わり で当たらない窓を鳴らす
        for u in dict.fromkeys(uu for _, _, uu in rows):
            if not cache.get(u):
                continue
            mine = [t for _, t, uu in rows if uu == u]
            for b in parse_blocks(cache[u]):
                live = (b['status'] == 'open' and b['sd'] <= TODAY <= b['ed']) or (b['status'] == 'before' and b['ed'] >= TODAY)
                if not live:
                    continue
                hit = any((t.get('startDate') == b['sd'].isoformat()) or (t.get('date') == b['ed'].isoformat()) for t in mine)
                if not hit:
                    fails.append((e['id'], -1, 'm-未登録窓', f"実頁の{b['status']}窓 {b['sd']} {b['st']}〜{b['ed']} {b['et']} が登録に無い", u))
        # (p) 🆕2026-12-01 抜き打ち 54240 アンセットシス＝e+ の「出演 アンセットシス(山中惇史、高橋優介)」なのに、
        #   カードの出演者は e+ のアーティストのリンクの名前「176」だけ。登録の時に読む出演欄（eplus_fill_performers）を、
        #   登録済みは一度も読み直していなかった（ぴあの 1614 ワイルドワンズと同じ型）。枠の FAIL には入れず別に書き出す
        _art = _cast_key(e.get('artist')) + '|' + _cast_key(e.get('name'))
        _miss = []
        for u in dict.fromkeys(uu for _, _, uu in rows):
            if not cache.get(u):
                continue
            try:
                _ps = _performers(cache[u])
            except Exception:
                _ps = []
            for p in _ps:
                for x in re.split(r'[（(、，,)）]', p):
                    x = x.strip()
                    k = _cast_key(x)
                    # 「高本一郎 リュート」＝名前のあとに楽器・役が付く形は、最初の語でも比べる（55409 で既に足した3人が鳴った）
                    k1 = _cast_key(x.split()[0]) if x.split() else ''
                    if len(k1) >= 2 and k1 in _art:
                        continue
                    # 🆕2026-12-04 抜き打ち 55580 千住真理子＝「丸山滋(ピアノ)」を括弧で切ると「ピアノ」が1人分の名前になり、
                    #   fix_cast_missing がカードに「ピアノ」を足すところだった＝楽器・役の言葉だけの切れ端は名前にしない
                    if _ROLE_ONLY.fullmatch(unicodedata.normalize('NFKC', x).strip(' []［］')):
                        continue
                    # 🆕2026-12-04 抜き打ち 7996 Banksia Trio＝「須川崇志[ベース]」の角括弧の役名と「with Strings and Special Guests」の添え書き
                    x = re.sub(r'\s*[\[［][^\]］]*[\]］]\s*', ' ', x).strip()
                    if not x or re.match(r'(?i)(with|and)\s', x) or re.search(r'(?i)guests?$|ほか$|他$', x):
                        continue
                    k = _cast_key(x)
                    k1 = _cast_key(x.split()[0]) if x.split() else ''
                    if len(k1) >= 2 and k1 in _art:
                        continue
                    if len(k) >= 2 and k not in _art and x not in _miss:
                        _miss.append(x)
        if _miss:
            cast_miss.append({'id': e['id'], 'names': _miss})

    # レポート（ASCII/日付のみ・日本語は出さない＝化けない）
    # 🆕2026-10-15 --all を回した印（朝の番人 shift_guard が見る＝宮ロック後夜祭の締切ズレが9日間放置された再発防止）
    if '--all' in args or '--third' in args:
        try:
            import os as _os
            _kind = 'all' if '--all' in args else 'third'
            _sp = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '.claude', 'state',
                                f"rec_eplus_{_kind}_{TODAY.strftime('%Y%m%d')}.txt")
            with open(_sp, 'w', encoding='utf-8') as _f:
                _f.write(f"entries={len(targ)} tickets={n_tk} fail={len(fails)}\n")
        except Exception:
            pass
    print(f"=== reconcile_eplus (today={TODAY}) 対象{len(targ)}エントリ / e+チケット{n_tk}枠 ===")
    if cast_miss:
        import os as _os
        json.dump(cast_miss, open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'tmp', 'eplus_cast_missing.json'),
                                  'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(f"🟠CAST 出演欄にあって登録の出演者に無い名前 {len(cast_miss)}エントリ → tmp/eplus_cast_missing.json（tools/fix_cast_missing.py --apply が足す）")
        for c in cast_miss[:30]:
            print(f"  id{c['id']} " + ' / '.join(c['names']))
    if not fails:
        print("✅ FAIL 0 — 全チケットが実ページのLDと一致（機械検証済み）")
        return 0
    print(f"🚨 FAIL {len(fails)}件（この枠だけ実ページで見直す）:")
    for cid, ti, code, detail, url in fails:
        print(f"  id{cid} t{ti} [{code}] {detail}")
        print(f"        {url}")
    return 1

if __name__ == '__main__':
    sys.exit(main())
