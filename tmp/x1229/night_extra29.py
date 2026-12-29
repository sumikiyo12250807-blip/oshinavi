# -*- coding: utf-8 -*-
# 12/10 夜 すちこ「集め先は全部のチケット売り場ね」
#  ＝夜の鎖（night_chain10 → night_more29）に入っていなかった「楽天チケット」と「こくちーずプロ」の段を足す。
#  0:30 以降に night_more29.py から呼ばれる。売り場は1つずつ（同時に叩かない）・06:10 を過ぎたら次の段に入らない。
#
#   python tmp/x1229/night_extra29.py                 … 夜の本番（新着へ入れる・commit だけ・push しない）
#   python tmp/x1229/night_extra29.py --dry           … 調べるだけ（件数を小さく・index.html に書かない・commit しない）
#   python tmp/x1229/night_extra29.py rakuten         … 楽天だけ（kokuchpro でこくちーずだけ）
#
# 段の並び
#  楽天：①自己テスト（rakuten_presale_harvest / rakuten_features_sweep / build_rakuten_entries）
#        ②rakuten_presale_harvest（post-sitemap の新しい番号2つ＝その時の最大番号を sitemap.xml で決める・1つずつ）
#        ③rakuten_features_sweep（特設ページ）→ そこからしか辿れない公演ページを 0.5秒あけて読む（過去公演は捨てる）
#        ④build_rakuten_entries（発売前を先に・genre:"new"）
#        ⑤二重を外す＝楽天の公演番号(rtXXXX)が登録にある／名前（角括弧を落とした形）が登録の名前・出演者にある／会場＋公演日が登録と同じ（疑い＝入れずに報告）
#        ⑥鍵の中で inject_built（新着へ・NEW_ORDER は後ろに足す）→ compact_events --apply → heal_head_compare（枠が消えたエントリ 0件）
#        ⑦番人 gate_fields・reconcile_rakuten --ids・check_order・画面の番人（新しく入れた id が鳴ったら外してもう一度）→ commit だけ
#  こくちーず：①自己テスト（kokuchpro_harvest / build_kokuchpro_entries / inject_kokuchpro）
#        ②kokuchpro_harvest を 100人ずつ（3秒あけは道具の中・主催者の連絡先など個人の情報は持たない）
#        ③build_kokuchpro_entries → ④inject_kokuchpro 調べるだけ（入る件数・二重で外れる件数）
#        ⑤🚨画面の linkDefs に key "kokuchpro" が無ければここで止める（ボタンが無いまま入れない）。あれば鍵の中で --apply → 楽天と同じ番人 → commit
import datetime, io, json, os, re, subprocess, sys, time, urllib.parse
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
import compact_events as C

ARGS = [a for a in sys.argv[1:]]
DRY = '--dry' in ARGS
ONLY = [a for a in ARGS if not a.startswith('--')]
D = 'tmp/x1229/extra_try/' if DRY else 'tmp/x1229/extra_n/'
os.makedirs(D, exist_ok=True)
LK = 'tmp/x1112/index.lock'
LOG = io.open('tmp/x1229/night_extra29.txt', 'a', encoding='utf-8')
_now = datetime.datetime.now()
DEADLINE = _now.replace(hour=6, minute=10, second=0, microsecond=0)
if _now.hour >= 12:
    DEADLINE += datetime.timedelta(days=1)
RES = {}
# 🆕12/10 楽天を鎖の先頭（夜の push のすぐあと）に移した＝売り場を叩くのは 0:30 から（12/5 すちこ「混まない時間に」）
if not DRY and (_now.hour >= 12 or (_now.hour == 0 and _now.minute < 30)):
    _go = datetime.datetime.combine(_now.date() + datetime.timedelta(days=1 if _now.hour >= 12 else 0), datetime.time(0, 30))
    while datetime.datetime.now() < _go:
        time.sleep(30)


def W(m):
    LOG.write(time.strftime('%m/%d %H:%M:%S ') + ('[試し] ' if DRY else '') + m + '\n'); LOG.flush()


def left():
    return (DEADLINE - datetime.datetime.now()).total_seconds()


def too_late(step):
    if not DRY and left() <= 0:
        W('⏰ 06:10 を過ぎた＝「%s」に入らない' % step)
        return True
    return False


def run(a, out, timeout=None):
    """1本ずつ回す。止めの時刻までしか待たない（--dry は1時間まで）。"""
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    if timeout is None:
        timeout = 3600 if DRY else max(120, int(left()))
    try:
        r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)
        rc, so, se = r.returncode, r.stdout or '', r.stderr or ''
    except subprocess.TimeoutExpired:
        rc, so, se = 'timeout', '', ''
    io.open(D + out, 'w', encoding='utf-8').write('rc=%s\n%s\n--stderr--\n%s' % (rc, so[-30000:], se[-8000:]))
    W('=== %s rc=%s' % (' '.join(a)[:110], rc))
    return rc, so, se


def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)


def unlock():
    if os.path.exists(LK):
        os.remove(LK)


def rd():
    return io.open('index.html', encoding='utf-8', newline='').read()


def wr(text):
    assert text.count('\r\r\n') == 0, 'CRCRLF'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)


def next_id(E):
    lb = json.load(io.open('.claude/state/last_batch.json', encoding='utf-8'))['batches']
    return max([e['id'] for e in E] + [b.get('id_to') or 0 for b in lb]) + 1


def selftests(tools):
    ok = True
    for t in tools:
        rc, so, se = run([t, '--selftest'], 'selftest_%s.txt' % os.path.basename(t)[:-3], timeout=300)
        if rc != 0:
            ok = False
            W('🚨 自己テストが通らない %s' % t)
    return ok


def head_compare():
    rc, so, se = run(['tmp/heal_head_compare_1805.py'], 'head_compare_%s.txt' % time.strftime('%H%M%S'), timeout=900)
    m = re.search(r'枠が消えたエントリ (\d+)件', so)
    n = int(m.group(1)) if m else -1
    W('HEAD比べ 枠が消えたエントリ %s件' % (n if n >= 0 else '（読めない）'))
    return n


def gates(tag, new_ids, vendor):
    """新しく入れた id だけを見る（既存の分は止めない＝gate_fields は普段から rc 1）。"""
    bad = set()
    newset = set(new_ids)
    rc1, t1, _ = run(['tools/gate_fields.py'], '%s_gate_fields_%s.txt' % (vendor, tag), timeout=1800)
    bad |= {int(i) for i in re.findall(r'\bid(\d+)\b', '\n'.join(x for x in t1.splitlines() if not re.match(r'\s*[MR] id\d+ ', x)))} & newset   # 🆕12/29 M（出演者の欄が公演名）・R（fes の札）は振り分けで直す知らせ＝外さない（楽天3件が落ちた）
    rcr = '-'
    if vendor == 'rakuten' and new_ids:
        rcr, tr, _ = run(['tools/reconcile_rakuten.py', '--ids', ','.join(map(str, new_ids))], 'rakuten_reconcile_%s.txt' % tag, timeout=3600)
        bad |= {int(i) for i in re.findall(r'🚨 id=(\d+)', tr)} & newset
        fe = sorted({int(i) for i in re.findall(r'❌ id=(\d+)', tr)} & newset)
        if fe:
            W('reconcile_rakuten 読めなかった（FETCH）%d件 %s＝外さない・朝に見る' % (len(fe), fe[:20]))
    rc2, t2, _ = run(['tools/check_order.js'], '%s_check_order_%s.txt' % (vendor, tag), timeout=900)
    if rc2 == 2:
        bad |= {int(i) for i in re.findall(r'(?<!\d)(\d{5,6})(?!\d)', t2)} & newset
    rc3, t3, _ = run(['tools/gate_badge_render.js'], '%s_render_%s.txt' % (vendor, tag), timeout=1800)
    ok3 = rc3 == 0 and '描画失敗0' in t3
    if not ok3:
        rep = t3
        if os.path.exists('tmp/gate_badge_render_report.txt'):
            rep += io.open('tmp/gate_badge_render_report.txt', encoding='utf-8').read()
        bad |= {int(i) for i in re.findall(r'(?<!\d)(\d{5,6})(?!\d)', rep)} & newset
    W('番人 %s %s：gate_fields rc %s／reconcile rc %s／check_order rc %s／画面 %s／新しい分で鳴った %d %s'
      % (vendor, tag, rc1, rcr, rc2, '描画失敗0' if ok3 else '🚨', len(bad), sorted(bad)[:20]))
    return bad, rc2, ok3


def remove_ids(bad, tag):
    lock(tag)
    try:
        h = rd()
        E = C.load(h)
        removed = [(e['id'], e['name']) for e in E if e['id'] in bad]
        E = [e for e in E if e['id'] not in bad]
        s, end, _ = C.locate(h)
        h = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
        mo = re.search(r'(const NEW_ORDER = )\[([0-9,\s]*)\]', h)
        cur = [int(x) for x in re.findall(r'\d+', mo.group(2)) if int(x) not in bad]
        h = h[:mo.start()] + mo.group(1) + '[' + ', '.join(map(str, cur)) + ']' + h[mo.end():]
        wr(h)
        pool = {e['id'] for e in E if e.get('genre') == 'new'}
        assert set(cur) == pool, '新着プールと NEW_ORDER がズレた'
    finally:
        unlock()
    W('番人に出た %d件を外した：%s' % (len(removed), removed))
    return removed


def after_inject(vendor, new_ids, msg, files):
    """番人 → 鳴った分を外してもう一度 → 通れば commit だけ。"""
    bad, rc2, ok3 = gates('1', new_ids, vendor)
    removed = []
    if bad:
        removed = remove_ids(bad, 'night_extra29_rm_' + vendor)
        bad, rc2, ok3 = gates('2', [i for i in new_ids if i not in bad], vendor)
    kept = [i for i in new_ids if i not in {r[0] for r in removed}]
    json.dump({'new_ids': kept, 'removed': removed, 'check_order_rc': rc2, 'render_ok': ok3, 'bad_left': sorted(bad)},
              io.open(D + '%s_result.json' % vendor, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if bad or rc2 == 2 or not ok3:
        W('🚨 %s 番人が通らない＝commit しない（朝にあたしが見る）' % vendor)
        return '番人が通らない＝commit していない（入れた %d件）' % len(kept)
    io.open(D + 'msg_%s.txt' % vendor, 'w', encoding='utf-8').write(
        msg % len(kept) + ('（番人に出た %d件は外した）' % len(removed) if removed else '') + '\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
        'Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    fs = [f for f in files + [D + '%s_result.json' % vendor, 'tmp/x1229/night_extra29.py', 'tmp/x1229/night_extra29.txt'] if os.path.exists(f)]
    rc, _, _ = run(['tmp/x1112/commit.py', D + 'msg_%s.txt' % vendor] + fs, 'commit_%s.txt' % vendor, timeout=900)
    W('commit %s rc %s %s' % (vendor, rc, io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[:200].replace('\n', ' ')))
    return '入れた %d件・番人を通して commit（push はしない）' % len(kept)


# ────────────────────────────── 楽天チケット ──────────────────────────────
RT_CODE = re.compile(r'ticket\.rakuten\.co\.jp/[^\s"\'<>]*?/(rt[0-9a-z]{4,8})/', re.I)


def rt_codes(text):
    return {c.lower() for c in RT_CODE.findall(urllib.parse.unquote(urllib.parse.unquote(text)))}


import unicodedata
STOP = re.compile(r'^(\d+|live|tour|presents|special|concert|コンサート|ライブ|ツアー|公演|一般視聴チケット|一般発売|全国ツアー|final!?|arena|ワンマン|ワンマンライブ)$', re.I)


def show_days(e):
    """公演日（date と dateLabel の「YYYY年M月D日」）＝枠の date は締切なので使わない。"""
    days = {e.get('date')} | {'%s-%02d-%02d' % (y, int(m), int(d))
                              for y, m, d in re.findall(r'(\d{4})年(\d{1,2})月(\d{1,2})日', e.get('dateLabel') or '')}
    days.discard(None)
    return days


def head_words(name):
    """名前を区切りで割った語のうち、4文字以上で一般語でないもの（n.SSign｜エンサイン → n.SSign・エンサイン）。"""
    s = unicodedata.normalize('NFKC', name or '').lower()
    return [w for w in re.split(r'[\s｜|【】≪≫\[\]「」『』()／/・:：〜~]+', s) if len(w) >= 4 and not STOP.match(w)]


def rk_keys(h, E, RH, BR):
    names = {RH.norm_name(e.get('name')) for e in E} | {RH.norm_name(e.get('artist')) for e in E}
    names.discard('')
    vd, byday = {}, {}
    for e in E:
        if e.get('venue') and e.get('date'):
            vd.setdefault((BR.venue_key(e['venue']), e['date']), []).append(e['id'])
        txt = unicodedata.normalize('NFKC', (e.get('name') or '') + ' ' + (e.get('artist') or '')).lower()
        for d in show_days(e):
            byday.setdefault(d, []).append((txt, e['id']))
    return rt_codes(h), names, vd, byday


def rk_classify(built, keys, RH, BR):
    codes, names, vd, byday = keys
    put, dup = [], []
    for e in built:
        c = rt_codes(json.dumps(e, ensure_ascii=False))
        if c & codes:
            dup.append((e, '楽天の公演番号が登録にある %s' % sorted(c & codes)[:3])); continue
        if RH.norm_name(e.get('name')) in names:
            dup.append((e, '同じ名前の登録がある')); continue
        hit = vd.get((BR.venue_key(e.get('venue') or ''), e.get('date')))
        if hit:
            dup.append((e, '会場＋公演日が登録と同じ（二重の疑い）id%s' % hit[:4])); continue
        ws = head_words(e.get('name'))[:1]   # 最初の語（出演者にあたる部分）だけ＝「大感謝祭2026」のような題の語で別の公演に当てない
        hit = sorted({i for d in show_days(e) for txt, i in byday.get(d) or [] if any(w in txt for w in ws)})
        if hit:
            dup.append((e, '名前の語＋公演日が登録と同じ（二重の疑い・別名）id%s' % hit[:4])); continue
        put.append(e)
    return put, dup


def stage_rakuten():
    import rakuten_harvest as RH
    import rakuten_perf_status as PS
    import build_rakuten_entries as BR
    W('##### 楽天チケット')
    if not selftests(['tools/rakuten_presale_harvest.py', 'tools/rakuten_features_sweep.py', 'tools/build_rakuten_entries.py']):
        return '自己テストが通らない＝止めた'
    # ② 入口＝post-sitemap の最大番号をいま調べる（番号が大きいほど新しい公演）
    body = PS.fetch('https://ticket.rakuten.co.jp/sitemap.xml')
    nums = sorted({int(n or 1) for n in re.findall(r'post-sitemap(\d*)\.xml', body)}, reverse=True)
    want = 1 if DRY else 2           # 中身のある番号をいくつ見るか（12/10 夜：28 は一覧にあるが中身0＝27・26 を見ることになる）
    W('post-sitemap の最大番号 %s → 中身のある新しい番号から %d つ見る' % (nums[:1], want))
    rows, stat = [], {'pages': 0, 'presale': 0, 'onsale': 0, 'soldout': 0, 'past': 0, 'error': 0, 'feature_pages': 0, 'feature_new': 0}
    seen = set()
    got = 0
    for n in nums[:want + 3]:
        if got >= want:
            break
        if too_late('楽天 post-sitemap%d' % n):
            break
        out = D + 'rk_map%d.json' % n
        a = ['tools/rakuten_presale_harvest.py', '--maps', str(n), '--out', out]
        if DRY:
            a += ['--limit', '30']
        rc, so, se = run(a, 'rk_map%d.txt' % n)
        if rc != 0 or not os.path.exists(out):
            W('楽天 post-sitemap%d が読めなかった rc=%s' % (n, rc)); continue
        x = json.load(io.open(out, encoding='utf-8'))
        m = re.search(r'見たページ (\d+)件', so)
        if not m or int(m.group(1)) == 0:
            W('楽天 post-sitemap%d は公演URL 0件＝次の番号へ' % n); continue
        got += 1
        stat['pages'] += int(m.group(1))
        for k in ('presale', 'onsale', 'soldout', 'past', 'error'):
            stat[k] += len(x.get(k) or [])
        for k in ('presale', 'onsale'):          # 発売前を先に
            for r in x.get(k) or []:
                if r['url'] not in seen:
                    seen.add(r['url']); rows.append(r)
    # ③ 特設ページ（/features/…）からしか辿れない公演ページ
    if not too_late('楽天 特設ページ'):
        out = D + 'rk_features.json'
        a = ['tools/rakuten_features_sweep.py', '--out', out]
        if DRY:
            a += ['--limit', '20']
        rc, so, se = run(a, 'rk_features.txt')
        if rc == 0 and os.path.exists(out):
            fx = json.load(io.open(out, encoding='utf-8'))
            stat['feature_pages'] = len(fx.get('pages') or [])
            h = rd()
            have = rt_codes(h) | rt_codes(' '.join(seen))
            extra = [u for u in fx.get('events') or [] if not (rt_codes(u) & have)]
            if DRY:
                extra = extra[:10]
            W('特設ページから辿れる公演ページ %d本・登録にも post-sitemap にも無い %d本を読む' % (len(fx.get('events') or []), len(extra)))
            today = datetime.date.today().isoformat()
            for u in extra:
                if too_late('楽天 特設ページの公演'):
                    break
                try:
                    rec = RH.parse_page(u, RH.fetch(u))
                except Exception as ex:
                    stat['error'] += 1; continue
                time.sleep(0.5)
                if not rec or not rec.get('name') or not rec.get('perfs'):
                    stat['error'] += 1; continue
                if max((p.get('end') or p['date']) for p in rec['perfs']) < today:
                    continue
                rows.append(rec); stat['feature_new'] += 1
    W('楽天 読んだページ %d（発売前 %d・販売中 %d・売り切れだけ %d・過去 %d・読めない %d）／特設ページ 中身あり %d・そこからだけの公演 %d'
      % (stat['pages'], stat['presale'], stat['onsale'], stat['soldout'], stat['past'], stat['error'], stat['feature_pages'], stat['feature_new']))
    if not rows:
        return '集まった公演 0件'
    # 組み立ての前に、登録済み（公演番号・名前）を外す＝読み直しの手間を減らす
    h = rd(); E = C.load(h)
    keys = rk_keys(h, E, RH, BR)
    pre = [r for r in rows if not (rt_codes(r['url']) & keys[0]) and RH.norm_name(r.get('name')) not in keys[1]]
    W('組み立ての前に登録済みを外した %d → %d' % (len(rows), len(pre)))
    # 🆕12/10 すちこ「楽天優先で」：名前で「登録済み」と外した楽天のページ＝ぴあ等のカードに楽天のボタンが無いまま捨てていた
    #   → 公演番号（rtXXXX）が index.html のどこにも無い分を「楽天のボタンを足す候補」として残す（朝にあたしが係と照らして足す）
    try:
        with io.open(D + 'rk_button_cands.txt', 'w', encoding='utf-8') as f:
            f.write('# 楽天のページはあるのに、OSHINAVI のどのカードからも楽天のそのページへ飛べない公演（名前で登録済みと外した分）\n')
            nb = 0
            for r in rows:
                if r in pre or (rt_codes(r['url']) & keys[0]):
                    continue
                nn = RH.norm_name(r.get('name'))
                ids = [e['id'] for e in E if RH.norm_name(e.get('name')) == nn][:6]
                f.write('%s\t%s\t%s\t%s\n' % (r['url'], r.get('name'), r.get('first'), ids)); nb += 1
        W('楽天のボタンを足す候補 %d件（%s）' % (nb, D + 'rk_button_cands.txt'))
        RES['rakuten_button_cands'] = nb
    except Exception as ex:
        W('🚨 楽天のボタン候補を書けなかった %r' % ex)
    if not pre:
        return '新しい公演 0件（読んだ %d・全部登録済み）' % stat['pages']
    # post-sitemap の行は公演の中身を持たない（perfs が件数）＝ここで 0.4秒あけて読み直す（build に一気に読ませない）
    recs = []
    for r in pre:
        if isinstance(r.get('perfs'), list):
            recs.append(r); continue
        if too_late('楽天 読み直し'):
            break
        try:
            rec = RH.parse_page(r['url'], RH.fetch(r['url']))
        except Exception:
            rec = None
        time.sleep(0.4)
        if rec and rec.get('name') and rec.get('perfs'):
            recs.append(rec)
        else:
            stat['error'] += 1
    json.dump(recs, io.open(D + 'rk_rows.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if too_late('楽天 組み立て'):
        return '06:10 を過ぎた＝組み立てない'
    # ④ 組み立て（id は仮・入れるときに振り直す）
    rc, so, se = run(['tools/build_rakuten_entries.py', D + 'rk_rows.json', '--start-id', '900000'], 'rk_build.txt')
    try:
        built = json.loads(so)
    except Exception:
        W('🚨 組み立ての出力が読めない rc=%s' % rc); return '組み立てが止まった'
    m = re.search(r'構築 (\d+)件 / skip (\d+)件', se)
    W('楽天 組めた %d件（skip %s）' % (len(built), m.group(2) if m else '?'))
    json.dump(built, io.open(D + 'rk_built.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # ⑤ 二重を外す（調べるだけ）
    put, dup = rk_classify(built, rk_keys(h, E, RH, BR), RH, BR)
    with io.open(D + 'rk_dup.txt', 'w', encoding='utf-8') as f:
        f.write('=== 楽天 組めた %d → 入れる %d / 二重で外す %d ===\n' % (len(built), len(put), len(dup)))
        for e, why in dup:
            f.write('外す\t%s\t%s\t%s\t%s\n' % (e.get('name', '')[:44], e.get('date'), e.get('venue', '')[:24], why))
        for e in put:
            pre_n = sum(1 for t in e.get('tickets') or [] if t.get('startDate'))
            f.write('入れる\t%s\t%s\t%s\t枠%d（発売前%d）\n' % (e.get('name', '')[:44], e.get('date'), e.get('venue', '')[:24], len(e.get('tickets') or []), pre_n))
    W('楽天 入れる %d件・二重で外す %d件（%s）' % (len(put), len(dup), D + 'rk_dup.txt'))
    RES['rakuten_counts'] = dict(stat, built=len(built), put=len(put), dup=len(dup))
    if DRY:
        return '調べるだけ：入れる %d件・二重で外す %d件' % (len(put), len(dup))
    if not put:
        return '新しい公演 0件'
    if too_late('楽天 投入'):
        return '06:10 を過ぎた＝入れない'
    # ⑥ 鍵の中で投入
    lock('night_extra29_rakuten')
    try:
        h = rd(); E = C.load(h)
        before = {e['id'] for e in E}
        put, dup2 = rk_classify(built, rk_keys(h, E, RH, BR), RH, BR)   # 鍵を待つ間に別の道具が入れた分も外す
        nid = next_id(E)
        for e in put:
            e['id'] = nid; nid += 1
        json.dump(put, io.open(D + 'rk_put.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        new_ids = []
        if put:
            rc, so, se = run(['tools/inject_built.py', D + 'rk_put.json'], 'rk_inject.txt', timeout=900)
            run(['tools/compact_events.py', '--apply'], 'rk_compact.txt', timeout=900)
            h = rd()
            new_ids = sorted(e['id'] for e in C.load(h) if e['id'] not in before)
            W('楽天 新しく入った %d件（id %s〜%s）・CRCRLF %d' % (len(new_ids), new_ids[:1], new_ids[-1:], h.count('\r\r\n')))
        hc = head_compare()
    finally:
        unlock()
    if not new_ids:
        return '入れる分が鍵の中で 0件になった'
    if hc != 0:
        W('🚨 楽天 HEAD比べで枠が消えたエントリ %s件＝commit しない（朝にあたしが見る）' % hc)
        return '入れた %d件・HEAD比べで枠が消えた %s件＝commit していない' % (len(new_ids), hc)
    return after_inject('rakuten', new_ids,
                        '12/29 夜通し（commit だけ）：楽天チケットの新しい公演を新着へ %d 件（すちこ「集め先は全部のチケット売り場ね」）＝'
                        'post-sitemap の新しい番号と特設ページから集め（rakuten_presale_harvest・rakuten_features_sweep）→ build_rakuten_entries '
                        '→ 登録済み（楽天の公演番号・名前・会場＋公演日）を外して inject_built（新着で止める・振り分けない）→ compact・HEAD比べ 0件 '
                        '→ 番人 gate_fields・reconcile_rakuten --ids・check_order・画面の番人',
                        ['index.html', D + 'rk_put.json', D + 'rk_dup.txt'])


# ────────────────────────────── こくちーずプロ ──────────────────────────────
def stage_kokuchpro():
    W('##### こくちーずプロ')
    if not selftests(['tools/kokuchpro_harvest.py', 'tools/build_kokuchpro_entries.py', 'tools/inject_kokuchpro.py']):
        return '自己テストが通らない＝止めた'
    step = 30 if DRY else 100        # 名前は全部で2万人あまり＝1晩で回り切らない。並びは講演向きの段→件数の多い順（道具の中）
    events, per_name, errors, total, skip = {}, 0, 0, None, 0
    # 12/10 すちこ「最近取り入れた売り場もコンプリート出来そう？」で見つけた穴＝毎晩 1人目から読み直していて 24,209人が一周しなかった
    #   → 前の晩の続きの番号を .claude/state/kokuchpro_skip.txt に残し、次の晩はそこから。全員を読み終えたら 0 に戻す（二十一周目）
    SKF = ROOT + '.claude/state/kokuchpro_skip.txt' if 'ROOT' in globals() else 'C:/Users/user/oshinavi/.claude/state/kokuchpro_skip.txt'
    if not DRY and os.path.exists(SKF):
        try:
            skip = int(io.open(SKF, encoding='utf-8').read().split()[0])
        except Exception:
            skip = 0
    W('こくちーず %d人目から（前の晩の続き）' % (skip + 1))
    _t0 = time.time()
    while True:
        if too_late('こくちーず %d人目から' % (skip + 1)):
            break
        if time.time() - _t0 > 1800:   # 12/29 ほかの集めの前に置く＝30分で切り上げて入れる（続きは次の晩）
            W('30分たった＝今夜の読みはここまで'); break
        out = D + 'kk_%04d.json' % skip
        rc, so, se = run(['tools/kokuchpro_harvest.py', '--names', str(step), '--skip', str(skip), '--out', out], 'kk_%04d.txt' % skip)
        if rc != 0 or not os.path.exists(out):
            W('こくちーず %d人目からが止まった rc=%s' % (skip + 1, rc)); break
        x = json.load(io.open(out, encoding='utf-8'))
        total = x.get('names_total')
        per_name += len(x.get('per_name') or [])
        errors += len(x.get('errors') or [])
        for ev in x.get('events') or []:
            events.setdefault(ev['uid'], ev)
        skip += step
        if not DRY:
            io.open(SKF, 'w', encoding='utf-8').write('%d\n' % (0 if total and skip >= total else skip))
        if DRY or not total or skip >= total:
            break
    W('こくちーず 名前 %d人を引いた（全 %s人・次は --skip %d から）・これからの講演 %d件・読めない %d' % (per_name, total, skip, len(events), errors))
    if not events:
        return '引いた %d人・これからの講演 0件' % per_name
    json.dump({'run': datetime.datetime.now().isoformat(timespec='seconds'), 'today': datetime.date.today().isoformat(),
               'events': list(events.values())}, io.open(D + 'kk_all.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rc, so, se = run(['tools/build_kokuchpro_entries.py', D + 'kk_all.json', '--out', D + 'kk_built.json'], 'kk_build.txt', timeout=900)
    if rc != 0 or not os.path.exists(D + 'kk_built.json'):
        return '組み立てが止まった'
    built = json.load(io.open(D + 'kk_built.json', encoding='utf-8'))['entries']
    rc, so, se = run(['tools/inject_kokuchpro.py', D + 'kk_built.json', '--report', D + 'kk_inject_dry.txt', '--cands', D + 'kk_button_cands.txt'],
                     'kk_inject_dry.txt.log', timeout=900)
    m = re.search(r'put=(\d+) dup=(\d+) cands=(\d+)', se)
    put, dup, cand = (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (-1, -1, -1)
    W('こくちーず 組めた %d件 → 入れる %d・URLが登録にある %d・名前×公演日が登録と同じ（ボタン候補） %d' % (len(built), put, dup, cand))
    RES['kokuchpro_counts'] = {'names': per_name, 'names_total': total, 'events': len(events), 'built': len(built), 'put': put, 'dup_url': dup, 'button_cands': cand}
    h = rd()
    ld = h[h.find('linkDefs'):]
    has_btn = re.search(r'key:\s*"kokuchpro"', ld[:20000]) is not None
    RES['kokuchpro_button'] = has_btn
    if not has_btn:
        W('🚨 画面の linkDefs に key "kokuchpro" が無い＝ボタンが出ない＝ここで止める（調べるだけ）')
        return '調べるだけで止めた（画面にこくちーずのボタンが無い）：入れる候補 %d件・二重 %d件・ボタン候補 %d件' % (put, dup, cand)
    if DRY:
        return '調べるだけ：入れる %d件・二重 %d件・ボタン候補 %d件' % (put, dup, cand)
    if put <= 0:
        return '新しい講演 0件'
    if too_late('こくちーず 投入'):
        return '06:10 を過ぎた＝入れない'
    lock('night_extra29_kokuchpro')
    try:
        before = {e['id'] for e in C.load(rd())}
        rc, so, se = run(['tools/inject_kokuchpro.py', D + 'kk_built.json', '--apply', '--report', D + 'kk_inject.txt', '--cands', D + 'kk_button_cands.txt'],
                         'kk_inject.txt.log', timeout=900)
        run(['tools/compact_events.py', '--apply'], 'kk_compact.txt', timeout=900)
        h = rd()
        new_ids = sorted(e['id'] for e in C.load(h) if e['id'] not in before)
        W('こくちーず 新しく入った %d件（id %s〜%s）・CRCRLF %d' % (len(new_ids), new_ids[:1], new_ids[-1:], h.count('\r\r\n')))
        hc = head_compare()
    finally:
        unlock()
    if not new_ids:
        return '入れた 0件（inject rc=%s）' % rc
    if hc != 0:
        W('🚨 こくちーず HEAD比べで枠が消えたエントリ %s件＝commit しない' % hc)
        return '入れた %d件・HEAD比べで枠が消えた %s件＝commit していない' % (len(new_ids), hc)
    return after_inject('kokuchpro', new_ids,
                        '12/29 夜通し（commit だけ）：こくちーずプロの講演会・トークショーを新着へ %d 件（すちこ「集め先は全部のチケット売り場ね」）＝'
                        'OSHINAVI の出演者の名前で RSS を引き 3秒あけて読む（kokuchpro_harvest・主催者の連絡先は持たない）→ build_kokuchpro_entries '
                        '→ inject_kokuchpro --apply（新着で止める）→ compact・HEAD比べ 0件 → 番人 gate_fields・check_order・画面の番人',
                        ['index.html', D + 'kk_inject.txt', D + 'kk_button_cands.txt'])


W('開始（止めの時刻 %s）%s' % (DEADLINE.strftime('%m/%d %H:%M'), ' '.join(ARGS)))
for v, fn in (('rakuten', stage_rakuten), ('kokuchpro', stage_kokuchpro)):
    if ONLY and v not in ONLY:
        continue
    done = D + v + '.done'
    if not DRY and os.path.exists(done):
        W(v + ' 済み'); continue
    if too_late(v):
        RES[v] = '06:10 を過ぎた＝入らなかった'; continue
    try:
        RES[v] = fn()
    except Exception as ex:
        RES[v] = '🚨 途中で止まった %r' % ex
    W('%s → %s' % (v, RES[v]))
    if not DRY:
        io.open(done, 'w', encoding='utf-8').write(str(RES[v]))
json.dump(RES, io.open(D + 'result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
W('おわり ' + json.dumps(RES, ensure_ascii=False))
