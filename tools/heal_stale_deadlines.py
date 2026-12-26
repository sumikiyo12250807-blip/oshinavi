# -*- coding: utf-8 -*-
"""隠れ枠ヒール（朝ルーチン常設）。

ぴあが「7/3より発売」のような単日形で出す枠は販売終了日が取れず startDate==date で登録される。
index.html renderCard の非表示判定
    if ((!t.startDate || startDate <= today) && date < today) return "";
により、この枠は発売日を過ぎた翌日から**買えるのに画面から消える**。
check_expired.py は「全枠死亡」のエントリしか拾わないため、他に生きた枠があるエントリの中では
永久に埋もれる（2026-07-10 に 96エントリ・149枠が埋もれていた）。

対象 = startDate == date かつ date <= today かつ not saleUntilSoldOut の枠を持つエントリ。
ぴあを再パースして正しい締切を取り込む。買える枠ゼロなら削除候補として報告（自動削除はしない）。

  python tools/heal_stale_deadlines.py            # 走査のみ（規模を出す）
  python tools/heal_stale_deadlines.py --build    # ぴあ再パース → tmp/heal_stale.json
  python tools/heal_stale_deadlines.py --apply    # 上記jsonを index.html に適用（tickets のみ置換）

--ids 154,292 を付けると隠れ枠の有無に関係なくそのエントリを対象にする（期限切れtriageの
救済変換＝「ぴあに買える枠があるのに登録に無い」子の再buildに使う）。

適用は tickets のみ。venue/dateLabel を上書きすると過去のQC手修正（空カッコ会場埋め等）が巻き戻る。
"""
import re, json, sys, io, time, datetime, os

# build_pia_entries も import 時に sys.stdout を包む。ここで TextIOWrapper を二重に被せると
# 先に作ったラッパーが閉じられて "I/O operation on closed file" になる。reconfigure なら安全。
sys.stdout.reconfigure(encoding='utf-8')
TODAY = datetime.date.today().isoformat()
OUT = 'tmp/heal_stale.json'
BAK_SUFFIX = 'heal_stale'


def load_events(h):
    m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', h, re.S)
    return m, json.loads(m.group(2))


def is_stale(t):
    sd, d = t.get('startDate'), t.get('date')
    return bool(sd and sd == d and d <= TODAY and not t.get('saleUntilSoldOut'))


def base_type(ty):
    """券種名から日付・時刻の部分を落とした基底名。ヒール前後の枠を突き合わせるキー。
    例「一般発売（熊本 9/5公演）7/14 10:00発売」→「一般発売（熊本 9/5公演）」
       「一般発売（熊本 9/5公演）〜9/4 23:59」  →「一般発売（熊本 9/5公演）」"""
    ty = re.sub(r'〜\s*\d{1,2}/\d{1,2}(?:\s*\d{1,2}:\d{2})?\s*$', '', ty or '')
    ty = re.sub(r'\d{1,2}/\d{1,2}(?:\s*\d{1,2}:\d{2})?\s*発売\s*$', '', ty)
    # 🆕2026-11-04 組み立てが「一般発売【当日券】」の札を残すようにした（抜き打ち 9241）。
    #   前の登録「一般発売（…）」と同じ枠として見る＝札が付いただけで安全弁が「消える」と止めないように
    ty = ty.replace('【当日券】', '')
    return ty.strip()


def perf_key(type_):
    """券種名から「どの公演の枠か」を取り出す（grow_from_audit と同じ流儀）。
    例「一般発売（石川 10/11公演）8/5 21:00発売」→「石川 10/11公演」"""
    m = re.search(r'[（(]([^（）()]*公演[^（）()]*)[）)]', type_ or '')
    return m.group(1).strip() if m else (type_ or '').strip()


def visible_slot(t, today):
    """index.html の表示ルールと同じ判定＝「画面にバッジとして出る枠か」。
    売り切れ・売り切れまで販売は常に表示。それ以外は締切が今日以降か、発売日がまだ先のもの。
    （出典 feedback_heal_flattens_ticket_types）"""
    if t.get('saleUntilSoldOut') or t.get('soldout'):
        return True
    sd, d = t.get('startDate'), (t.get('date') or '')
    return not ((not sd or sd <= today) and d < today)


def _url_id(u):
    """飛び先の「売り場の番号」＝eventBundleCd／eventCd／lotRlsCd。番号が無ければURLそのまま。
    🚨2026-09-14 追加＝ぴあは同じ売り場を ticket.pia.jp/pia/event.do?eventCd=X と
    t.pia.jp/pia/event/event.do?eventCd=X の2通りで書く。URLの文字で比べると同じ枠を「消える」と数え、
    安全弁が5件（5155・5332・5411・7326・8405）を止めた＝どれもぴあで無くなった枠は0だった。"""
    m = re.search(r'(eventBundleCd|eventCd|lotRlsCd)=(\w+)', u or '')
    return '%s=%s' % m.groups() if m else (u or '').strip()


def slot_key(t):
    """🚨2026-09-02 追加。安全弁の比較キー＝「券種の基底名＋飛び先（売り場の番号）」。
    perf_key は同じ公演の券種違いを「兵庫 9/17公演」1つに潰すので、
    id3853 阪神×広島の12枠→1枠（券種ごとに別 eventCd）を検知できなかった。
    公演で畳まず、券種と売り場で見る。（feedback_heal_flattens_ticket_types）
    飛び先はURLの書き方でなく売り場の番号で比べる（2026-09-14・_url_id）。"""
    return (base_type(t.get('type')), _url_id(t.get('url')))


def carry_start_dates(old_tickets, new_tickets):
    """ヒール前の隠れ枠が持っていた「発売開始日」を、ヒール後の枠に引き継ぐ。

    ぴあは発売時刻を過ぎると同じ枠を「受付中 〜9/4 23:59」と出すので、再パースした枠には
    startDate が付かない（＝発売日が消える）。それだと当日のカードが「本日発売」でなく
    「販売中」になり、いつ発売されたかも分からなくなる。事実として持っていた発売日は残す。
    （ユーザー指示 2026-07-14「本日発売をいつまでか表示して」）"""
    old_start = {}
    old_type = {}
    for t in old_tickets or []:
        sd = t.get('startDate')
        if sd and sd == t.get('date'):          # 隠れ枠＝単日形（発売日のみ判明）
            old_start[base_type(t.get('type'))] = sd
            old_type[base_type(t.get('type'))] = t.get('type')
    today = datetime.date.today().isoformat()
    carried = 0
    for t in new_tickets or []:
        if t.get('startDate') or t.get('soldout'):
            continue
        sd = old_start.get(base_type(t.get('type')))
        if sd and t.get('date') and sd < t['date']:   # 発売日 < 締切 のときだけ
            if sd > today:
                # 🆕2026-11-21夜 id55704 全同志社メサイア演奏会＝ぴあの見直し（発売前だけのエントリ）で
                #   「11/30 10:00発売」が「〜12/15 23:59」＋startDate 11/30 に化け、発売時刻が消えた（gate_badge_render A で夜の push が止まった）。
                #   まだ発売前の枠は元の「M/D HH:MM発売」の形のまま置く（締切は発売日の昼のヒールで入る）
                t['type'] = old_type[base_type(t.get('type'))]
                t['date'] = sd
            t['startDate'] = sd
            carried += 1
    return carried


def pia_urls(ev):
    urls = []
    p = (ev.get('links') or {}).get('pia')
    if p and 'pia' in p:
        urls.append(p)
    for t in ev.get('tickets', []):
        u = t.get('url')
        if u and 'pia' in u and u not in urls:
            urls.append(u)
    return urls


def scan(EVENTS):
    out = []
    for e in EVENTS:
        stale = [t for t in e.get('tickets', []) if is_stale(t)]
        if stale:
            out.append((e, stale))
    return out


def arg_ids():
    if '--ids' not in sys.argv:
        return None
    raw = sys.argv[sys.argv.index('--ids') + 1]
    return [int(x) for x in raw.replace(' ', '').split(',') if x]


def keep_past_start(old, new, today):
    """🆕2026-12-27 ぴあのページは終わった公演を出さない＝作り直すと会期の始まりが後ろへ縮む（57594 BUCK∞TICK・60310 Number_i）。
    今の会期が「A〜B」で A がもう過ぎていて、作り直しの始まりが A より後なら、始まりは A のまま残す（公演日は事実の会期）"""
    ds = lambda s: ['%s-%02d-%02d' % (y, int(m), int(d)) for y, m, d in re.findall(r'(\d{4})年(\d+)月(\d+)日', s or '')]
    a, b = ds(old), ds(new)
    if len(a) < 2 or not b or not (a[0] < today and a[0] < b[0]):
        return new
    if a[1] == b[-1]:
        return old
    head = re.match(r'^[^〜\s]*', old).group(0)
    tail = re.search(r'(\d{4}年\d+月\d+日(?:\([^)]*\))?)(?!.*\d{4}年\d+月\d+日)', new).group(1)
    return head + '〜' + tail + re.sub(r'^\S*', '', old, count=1)


def main():
    h = open('index.html', encoding='utf-8').read()
    m, EVENTS = load_events(h)
    ids = arg_ids()
    if ids:
        byid = {e['id']: e for e in EVENTS}
        targets = [(byid[i], []) for i in ids if i in byid]
        # 同日に隠れ枠ヒールも走るので、そちらの成果物/backupを踏まないよう名前を分ける
        global OUT, BAK_SUFFIX
        OUT, BAK_SUFFIX = 'tmp/heal_ids.json', 'rescue'
    else:
        targets = scan(EVENTS)

    if '--apply' in sys.argv:
        if not os.path.exists(OUT):
            print(f'!! {OUT} が無い。先に --build を実行して。'); return
        # --ids で build したのに --apply に --ids を付け忘れると、前の便の heal_stale.json を
        # 当ててしまう（2026-09-19 21:06 に176件分を当てかけた）。古い取り直しは当てない。
        IDS_OUT = 'tmp/heal_ids.json'
        if (not ids and os.path.exists(IDS_OUT) and '--force-old' not in sys.argv
                and os.path.getmtime(IDS_OUT) > os.path.getmtime(OUT)):
            print(f'!! 直前の取り直しは --ids 版（{IDS_OUT} の方が新しい）。--apply にも同じ --ids を付けて。'
                  f'（{OUT} を本当に当てるなら --force-old）'); return
        age_h = (time.time() - os.path.getmtime(OUT)) / 3600
        if age_h > 2 and '--force-old' not in sys.argv:
            print(f'!! {OUT} は {age_h:.1f} 時間前の取り直し。--ids で build したなら --apply にも同じ --ids を付けて。'
                  f'（本当に古いのを当てるなら --force-old）'); return
        built ={o['id']: o for o in json.load(open(OUT, encoding='utf-8'))}
        changed = carried = kept_n = sold_n = datefix_n = 0
        blocked = []
        FORCE = '--force-shrink' in sys.argv
        today = f'{datetime.date.today():%Y-%m-%d}'
        for e in EVENTS:
            o = built.get(e.get('id'))
            if not o or o.get('status') != 'convert' or not o.get('tickets'):
                continue
            # 🚨🚨【2026-08-06 実害から追加した安全弁】
            #    ぴあが混雑ページ(sorry.pia.jp)を返すと build() は「その会場の枠が無い」と読む。
            #    tickets を丸ごと置き換えるこの処理は、**まだ締切が来ていない実在の枠を消す**。
            #    実害＝2735 THEカルテットが3会場→1枠／615 稲垣潤一の埼玉9/5枠が消滅。
            #    → 「生きている枠(締切が今日以降)が置換で失われる」なら適用しない。
            #    期限切れ枠が落ちるのは正常なので、生きている枠だけを比べる。
            # 🆕2026-11-04 売り切れの印付きの枠は締切が過ぎても画面に「予定枚数終了」で出ている（公演がこれからなら）
            #    ＝消えたら実害。5162 山本彩で宮城・広島・大阪の売り切れ3枠が黙って消えた → 生きている枠に数える
            ent_live = (e.get('date') or '') >= today
            live_old = {perf_key(t.get('type')) for t in (e.get('tickets') or [])
                        if (t.get('date') or '') >= today or (t.get('soldout') and ent_live)}
            live_new = {perf_key(t.get('type')) for t in o['tickets']
                        if (t.get('date') or '') >= today or (t.get('soldout') and ent_live)}
            lost = live_old - live_new
            lost = {p for p in lost if not any('（' + p + '）' in s for s in (o.get('sold') or []))}   # 🆕11/4 売り切れの回は印で残す
            if lost and not FORCE:
                blocked.append((e['id'], e.get('artist', ''), sorted(lost)))
                continue
            # 🚨🚨【2026-09-02 追加の第2段】上の安全弁は perf_key＝公演単位でしか見ないので、
            #    「同じ公演の券種違いが丸ごと消える」型を素通りさせる（id3853 阪神×広島 12枠→1枠）。
            #    こちらは券種の基底名＋飛び先URLで、しかも「画面に出ている枠」で比べる。
            #    非ぴあ枠は下の keep で据え置かれるので比較から外す。
            vis_old = {slot_key(t) for t in (e.get('tickets') or [])
                       if visible_slot(t, today)
                       and (not (t.get('url') or '') or 'pia.jp' in (t.get('url') or ''))}
            vis_new = {slot_key(t) for t in o['tickets'] if visible_slot(t, today)}
            lost_slots = vis_old - vis_new
            # 🆕2026-11-04 ぴあで予定枚数終了の回は下で売り切れの印を付けて残す＝「消える」に数えない
            lost_slots = {k for k in lost_slots if k[0] not in set(o.get('sold') or [])}
            if lost_slots and not FORCE:
                blocked.append((e['id'], e.get('artist', ''),
                                sorted(f'{k[0]}' for k in lost_slots)))
                continue
            carried += carry_start_dates(e.get('tickets'), o['tickets'])
            # 🚨 build() はぴあ枠しか作らない。素直に置換すると e+/楽天/ローチケの枠が消える
            #    （2026-08-05・ネクライトーキー3545のローチケ3枠が消えるところだった）。
            #    ただし同じ公演をぴあ側が持ち始めていたら二重表示になるので、公演単位で名寄せし
            #    「ぴあに無い公演の非ぴあ枠」だけ据え置く（購入先の優先はぴあ>ローチケ）。
            # 🚨2026-09-16 追加＝同じ公演でも「ぴあに無い受付」の非ぴあ枠は残す。
            #    旧＝公演単位で名寄せしたので、ぴあがその公演を売り始めると **ローチケだけのプレリク先行まで** 落ちた
            #    （5717 一青窈 宮崎・鹿児島の抽選プレリク2次 9/16 12:00＋一般 9/26 の4枠。HEAD突合で発見・手で戻した）。
            #    券種名（県 公演日）が同じ枠だけを「ぴあと二重」とみなして落とす（購入先の優先はぴあ>ローチケのまま）。
            # 🚨2026-10-31 追加＝券種名（県 公演日）が同じでも、締切（date）がぴあと違う非ぴあ枠は残す
            #    （2544 ウルトラヒーローズ 千葉11/14＝ぴあ〜11/9・楽天〜11/13 の楽天枠が朝・昼と2回続けて落ちた）。
            newkd = {(perf_key(t.get('type')), base_type(t.get('type')), t.get('date')) for t in o['tickets']}
            newk = {perf_key(t.get('type')) for t in o['tickets']}
            newbase = {base_type(t.get('type')) for t in o['tickets']}
            keep = [t for t in (e.get('tickets') or [])
                    if (t.get('url') or '') and 'pia.jp' not in (t.get('url') or '')
                    and (perf_key(t.get('type')) not in newk or base_type(t.get('type')) not in newbase
                         or (perf_key(t.get('type')), base_type(t.get('type')), t.get('date')) not in newkd)]
            kept_n += len(keep)
            # 🆕2026-11-04 抜き打ち 5162（福岡 2/6）＝作り直しに出てこない古いぴあの枠のうち、ぴあで「予定枚数終了・完売」の回は
            #   消さずに売り切れの印で残す（DELETE_GATE 5章）。発売日に売り切れた隠れ枠（画面に出ていない＝安全弁が見ない）がここで落ちていた
            soldk = set(o.get('sold') or [])
            sold_keep = []
            # 🆕2026-11-04 夕：券種名だけで「作り直しにある」と見ると、同じ「一般発売」の別の回（5162 山本彩の宮城・広島・大阪・福岡）の
            #   売り切れ枠まで落ちた＝券種名＋公演（県・日付）の組で比べる。すでに売り切れの印が付いた枠は、公演がこれからなら印のまま残す
            newslot = {(base_type(t.get('type')), perf_key(t.get('type'))) for t in o['tickets']}
            for t in e.get('tickets') or []:
                u = t.get('url') or ''
                if (u and 'pia.jp' not in u) or (base_type(t.get('type')), perf_key(t.get('type'))) in newslot:
                    continue
                if t.get('soldout'):
                    if ent_live:
                        sold_keep.append(t)
                elif base_type(t.get('type')) in soldk or any('（' + perf_key(t.get('type')) + '）' in s for s in soldk):
                    sold_keep.append(dict(t, soldout=True, soldoutSince=today))
            sold_n += len(sold_keep)
            e['tickets'] = list(o['tickets']) + keep + sold_keep
            # 🆕🚨2026-11-05 カードの日付も売り場に合わせる（すちこ「日付の間違いは一番やってはいけない」）。
            #   ぴあのページが1つだけ・ほかの売り場の枠が無いカードで、作り直したカードの日付（公演日）が今と違えば差し替える。
            #   複数ページのツアーは tools/fill_span_from_slots.py（prepush）と gate_fields P で守る
            if o.get('nurl') == 1 and o.get('date') and o.get('dateLabel') and not keep \
                    and not [t for t in e['tickets'] if (t.get('url') or '') and 'pia.jp' not in (t.get('url') or '')]:
                o['dateLabel'] = keep_past_start(e.get('dateLabel'), o['dateLabel'], today)
                _dp = lambda s: re.match(r'^[^\s（]*', s or '').group(0)
                if o['date'] != e.get('date') or _dp(o['dateLabel']) != _dp(e.get('dateLabel')):
                    print(f"  📅 id={e['id']} カードの日付: {e.get('date')} ｜ {e.get('dateLabel')} → {o['date']} ｜ {o['dateLabel']}")
                    e['date'], e['dateLabel'] = o['date'], o['dateLabel']
                    datefix_n += 1
            changed += 1
        left = sum(1 for _, s in scan(EVENTS) for _ in s)
        bak = f'index.html.bak_{datetime.date.today():%m%d}_{BAK_SUFFIX}'
        open(bak, 'w', encoding='utf-8').write(h)
        new_arr = json.dumps(EVENTS, ensure_ascii=False, indent=2)
        open('index.html', 'w', encoding='utf-8').write(h[:m.start()] + m.group(1) + new_arr + m.group(3) + h[m.end():])
        dels = [o for o in built.values() if o.get('status') == 'delete']
        wpia = [o for o in built.values() if o.get('status') == 'WPIA']
        print(f'=== {changed}件 適用 / 発売日引き継ぎ {carried}枠 / 非ぴあ据置 {kept_n}枠 / 🆕売り切れの印で残した {sold_n}枠 / 🆕カードの日付を直した {datefix_n}件 / 残り隠れ枠 {left} (backup: {bak}) ===')
        if blocked:
            print(f'\n🛡️ 生きた枠が消えるので適用しなかった {len(blocked)}件'
                  f'（ぴあの混雑ページ疑い。実ページを単発で確認してから手で直すこと）:')
            for i, name, lost in blocked:
                print(f'  id={i} {name[:26]} ← 消えるはずだった公演: {", ".join(lost)[:70]}')
        if dels:
            print(f'\n🚨 買える枠ゼロ = 削除候補 {len(dels)}件（ユーザーOK後に削除）:')
            for o in dels:
                print(f"  id={o['id']} {o.get('artist','')}")
        if wpia:
            print(f'\n🚨 w.pia.jp直販形式 {len(wpia)}件＝機械照合できない（削除NG・実ページを目視）:')
            for o in wpia:
                print(f"  id={o['id']} {o.get('artist') or ''} {(o.get('urls') or [''])[0]}")
        dead = [o for o in built.values() if o.get('status') == 'DEAD_URL']
        if dead:
            print(f'\n🚨🚨 ぴあURLが無効化 {len(dead)}件＝**削除候補ではない**'
                  f'（ぴあがeventCdを消してツアーbundleに作り直した疑い。後継URLを探して貼り替える）:')
            for o in dead:
                print(f"  id={o['id']} {o.get('artist') or ''}")
                print(f"      python tools/pia_kw_search.py \"{o.get('artist') or ''}\"")
        return

    nslot = sum(len(s) for _, s in targets)
    print(f'=== 隠れ枠スキャン (today={TODAY}) ===')
    print(f'  対象エントリ {len(targets)}件 / 隠れ枠 {nslot}枠')
    for e, s in sorted(targets, key=lambda x: -len(x[1]))[:20]:
        print(f"  id={e['id']:<5} {(e.get('artist') or '')[:28]:<30} 隠れ{len(s)}/全{len(e.get('tickets',[]))}枠")
    if len(targets) > 20:
        print(f'  … 他 {len(targets)-20}件')

    if '--build' not in sys.argv:
        print('\n(走査のみ。ぴあ再パースするなら --build)')
        return

    sys.path.insert(0, 'tools')
    from build_pia_entries import build, WpiaFormPage, PiaEventGone
    out = []
    for n, (ev, _) in enumerate(targets, 1):
        i = ev['id']
        urls = pia_urls(ev)
        if not urls:
            out.append({'id': i, 'status': 'NO_PIA_URL', 'artist': ev.get('artist', '')})
            print(f'[{n}/{len(targets)}] {i} NO_PIA_URL ⚠️非ぴあ＝要WebFetch'); continue
        try:
            ne = build({'newid': i, 'artist': ev.get('artist', ''), 'urls': urls})
        except PiaEventGone as ex:
            # 🚨ぴあがeventCdを無効化した＝「買える枠ゼロ」ではない。削除候補に混ぜると
            # 販売中の興行を消す（2026-08-12 ザ・シスターズハイ/PompadollS）。後継URLを探す枠。
            # ただし**1回のエラーページを信じない**＝ぴあは一瞬だけ「ご確認ください」を返すことがある
            # （同日実測＝3930 権田晃朗が走査ではDEAD、直後の単独再取得では正常＝偽陽性）。
            ne = None
            for wait in (8, 15):
                time.sleep(wait)
                try:
                    ne = build({'newid': i, 'artist': ev.get('artist', ''), 'urls': urls})
                    break
                except PiaEventGone:
                    ne = None
                except Exception:
                    ne = None
                    break
            if ne is None:
                out.append({'id': i, 'status': 'DEAD_URL', 'artist': ev.get('artist', ''),
                            'urls': urls, 'err': str(ex)[:160]})
                print(f"[{n}/{len(targets)}] {i} 🚨ぴあURLが無効化（3回とも）＝削除NG・後継URLを探す "
                      f"({ev.get('artist','')})  → python tools/pia_kw_search.py \"{ev.get('artist','')}\"")
                time.sleep(1.2); continue
            print(f'[{n}/{len(targets)}] {i} 🔁RETRY 無効ページは偽陽性→{len(ne["tickets"])}枠を回収')
        except WpiaFormPage:
            # w.pia.jp直販形式＝券種カードが無いだけで販売中のことがある。絶対に削除候補にしない。
            out.append({'id': i, 'status': 'WPIA', 'artist': ev.get('artist', ''), 'urls': urls})
            print(f"[{n}/{len(targets)}] {i} 🚨w.pia.jp直販形式＝機械照合不可・削除NG・要目視 ({ev.get('artist','')})")
            time.sleep(1.2); continue
        except Exception as ex:
            out.append({'id': i, 'status': 'ERROR', 'artist': ev.get('artist', ''), 'err': str(ex)[:120]})
            print(f'[{n}/{len(targets)}] {i} ERROR {str(ex)[:60]}'); time.sleep(2.0); continue
        if ne is None:
            # 🚨「買える枠ゼロ」は間を空けて単独リトライしてから信じる。ぴあは連続アクセス時、
            # 例外も429も返さずに券種カードの無いページを返すことがある（reconcile_pia に同じ
            # 対策を入れた日の午後、ここで再発＝関西フィル2477が生きているのに削除候補に出た。
            # 実ページは「一般発売 受付中 〜11/25 23:59」で、リトライしたら普通に取れた）。
            # 削除は不可逆なので、ここだけは遅くなっても確かめる。
            for wait in (6, 12):
                time.sleep(wait)
                try:
                    ne = build({'newid': i, 'artist': ev.get('artist', ''), 'urls': urls})
                except Exception:
                    ne = None
                if ne is not None:
                    print(f'[{n}/{len(targets)}] {i} 🔁RETRY 0枠は偽陽性→{len(ne["tickets"])}枠を回収')
                    break
        if ne is None:
            out.append({'id': i, 'status': 'delete', 'artist': ev.get('artist', ''), 'urls': urls})
            print(f'[{n}/{len(targets)}] {i} 買える枠ゼロ→削除候補（単独リトライ2回でも0枠）')
        else:
            import build_pia_entries as _BP
            out.append({'id': i, 'status': 'convert', 'artist': ev.get('artist', ''), 'tickets': ne['tickets'],
                        'sold': (_BP._SOLD.get(i) or []),
                        # 🆕2026-11-05 カードの日付も持っておく（27062＝ぴあが 1/15→1/14 に変えたのに受付だけ直ってカードは古いまま）
                        'date': ne.get('date'), 'dateLabel': ne.get('dateLabel'), 'nurl': len(urls)})
            print(f"[{n}/{len(targets)}] {i} convert {len(ne['tickets'])}枠")
        time.sleep(1.2)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nc = sum(1 for o in out if o['status'] == 'convert')
    nd = sum(1 for o in out if o['status'] == 'delete')
    ng = sum(1 for o in out if o['status'] == 'DEAD_URL')
    print(f'\n=== convert {nc} / 削除候補 {nd} / 🚨ぴあURL無効化 {ng} → {OUT} (適用は --apply) ===')
    if ng:
        print('   ※ぴあURL無効化は削除候補ではない。pia_kw_search.py で後継URLを探すこと。')


if __name__ == '__main__':
    main()
