# -*- coding: utf-8 -*-
"""【e+ 公演の抜けを足す】gate_eplus_tour_shows の報告（tmp/gate_eplus_tour_report.txt）の「🚨 id=… ＋n公演」を、
その公演のページ（-P の URL）から枠を作ってカードに足す。今ある枠は消さない・書き換えない（足し算だけ）。

🚨 なぜ作ったか（2026-12-17 夕方）
  番人 gate_eplus_tour_shows は 11/13 に作ったが、鳴った分を足す道具が無く、12/7〜12/17 は毎日 50〜70件を
  「件数だけ」書いて放っていた（feedback_gate_count_only_is_not_a_gate と同じ型）。
  例＝aiko Live Tour「Love Like Pop vol.26」30572 に 2/17・2/18 日本武道館（受付あり）が無い。

作り方（eplus_harvest の組み立てと同じ文字の形）
  受付中・受付前の窓 → 窓ごとに1枠「券種名（県 M/D公演）〜M/D HH:MM」または「…M/D HH:MM発売」＋startDate
  買える窓が無く「予定枚数終了」の公演 → 売り切れの枠を1つ（売り切れでも公演がこれからなら載せる）
  同じ URL がもうどこかのカードにある公演は足さない。読めない公演は触らずに報告。

使い方:
  python tools/add_eplus_tour_shows.py            # 下見（売り場を読んで、足す枠を出すだけ）
  python tools/add_eplus_tour_shows.py --apply    # 鍵 tmp/x1112/index.lock を取って足す
  python tools/add_eplus_tour_shows.py --apply --report tmp/x1217/tour_report17.txt   # 写しておいた報告から
足したあとは reconcile_eplus --ids <足したid> で照合する（FAIL は fix_eplus_fails）。
🚨 e+ を叩くほかの道具と同時に回さない（503）。売り場を読むのは夜中 0:30〜か平日の昼。
"""
import datetime, importlib.util, io, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compact_events as C

TODAY = datetime.date.today()
REPORT = 'tmp/gate_eplus_tour_report.txt'
OUT = 'tmp/add_eplus_tour_report.txt'
LK = 'tmp/x1112/index.lock'


def _load(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    argv = sys.argv
    sys.argv = [path, '__lib__']
    try:
        sp.loader.exec_module(m)
    except SystemExit:
        pass
    finally:
        sys.argv = argv
    return m


def strip_q(u):
    return re.sub(r'\?.*$', '', u or '')


def read_report(path):
    """{id: [(iso, pref, venue, state, url)]}"""
    out, cur = {}, None
    for ln in io.open(path, encoding='utf-8'):
        m = re.match(r'🚨 id=(\d+) ', ln)
        if m:
            cur = int(m.group(1)); out[cur] = []; continue
        m = re.match(r'\s+(\d{4}-\d{2}-\d{2}) (\S*) (.*?) (受付あり|予定枚数終了)\s+(https://eplus\.jp/sf/detail/\S+)', ln)
        if m and cur is not None:
            out[cur].append(m.groups())
        elif not ln.startswith(' '):
            cur = None
    return out


def sold_window(eh, html):
    """予定枚数終了の窓のうち締切がいちばん遅いもの（ラベル・締切）"""
    best = None
    for sec in re.split(r'(?=<section class="block-ticket">)', html)[1:]:
        body = sec.split('</section>', 1)[0]
        if '予定枚数終了' not in body:
            continue
        hm = re.search(r'block-ticket__header[^>]*>(.*?)</header>', body, re.S)
        txt = eh._flat(hm.group(1) if hm else body)
        m = eh._PERIOD.search(txt)
        if not m:
            continue
        g = m.groups()
        ed = datetime.date(int(g[5]), int(g[6]), int(g[7]))
        label = re.sub(r'受付期間.*', '', txt)
        label = re.sub(r'[★☆◇◆■◎●▲△▼▽※]', '', label)
        label = re.sub(r'(先着|抽選)\s*(先着|抽選)', r'\1', label)
        label = re.sub(r'\s+', '', label) or '先着一般発売'
        if not best or ed > best[1]:
            best = (label, ed, '%d:%s' % (int(g[8]), g[9]))
    return best


def make_slots(eh, html, iso, pref, state):
    pref = eh.short_pref(pref)
    tm = ''
    for ev in eh.parse_ld(html):
        if ev.get('date') == iso and ev.get('time'):
            tm = ev['time']; break
    md = eh.md(iso)
    out = []
    for w in eh.parse_windows(html):
        if w['status'] == 'ended' or w['ed'] < TODAY:
            continue
        wlabel = re.sub(r'\s+', '', w['label']) or ((w['kind'] or '先着') + '一般発売')
        same_day = str(w['ed']) == iso
        scope = '%s %s%s' % (pref, md, (' %s公演' % tm) if (same_day and tm) else '公演')
        if w['sd'] >= TODAY:
            typ = '%s（%s）%d/%d %s発売' % (wlabel, scope, w['sd'].month, w['sd'].day, w['st'])
            tk = {'type': eh.fix_half_kana(typ), 'date': str(w['ed']), 'startDate': str(w['sd'])}
        else:
            typ = '%s（%s）〜%d/%d %s' % (wlabel, scope, w['ed'].month, w['ed'].day, w['et'])
            tk = {'type': eh.fix_half_kana(typ), 'date': str(w['ed'])}
        out.append(tk)
    if not out and state == '予定枚数終了':
        sw = sold_window(eh, html)
        if sw:
            label, ed, et = sw
            typ = '%s（%s %s公演）〜%d/%d %s' % (label, pref, md, ed.month, ed.day, et)
            out.append({'type': eh.fix_half_kana(typ), 'date': str(ed), 'soldout': True, 'soldoutSince': str(TODAY)})
    return out


def main():
    apply = '--apply' in sys.argv
    eh = _load('eh', 'tools/eplus_harvest.py')
    src = REPORT
    if '--report' in sys.argv:
        src = sys.argv[sys.argv.index('--report') + 1]
    rep = read_report(src)
    t = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(t)
    have = {strip_q(tk.get('url')) for e in E for tk in e.get('tickets') or []}
    plan, unread, L = {}, [], []
    n = 0
    for i, shows in rep.items():
        for iso, pref, venue, state, u in shows:
            u = strip_q(u)
            if u in have:
                continue
            if n:
                time.sleep(1.5)
            n += 1
            try:
                html = eh.fetch(u)
            except Exception as ex:
                html = ''
            if not html:
                unread.append((i, u, '読めない')); continue
            sl = make_slots(eh, html, iso, pref, state)
            if not sl:
                unread.append((i, u, '買える窓も売り切れの窓も取れない')); continue
            for tk in sl:
                tk['url'] = u
            plan.setdefault(i, []).extend(sl)
    L.append('=== add_eplus_tour_shows (today=%s) 報告 %d件・公演ページ %d ===' % (TODAY, len(rep), n))
    L.append('足す %d件 %d枠 / 足さない公演 %d' % (len(plan), sum(len(v) for v in plan.values()), len(unread)))
    by = {e['id']: e for e in E}
    for i, sl in plan.items():
        L.append('➕ id=%s %s' % (i, (by.get(i, {}).get('name') or '')[:40]))
        for tk in sl:
            L.append('    %s%s  %s' % (tk['type'], ' 🔴売り切れ' if tk.get('soldout') else '', tk['url']))
    for i, u, why in unread:
        L.append('⚠️ id=%s %s %s' % (i, why, u))
    done = []
    if apply and plan:
        while True:
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_eplus_tour_shows'); os.close(fd); break
            except FileExistsError:
                time.sleep(15)
        try:
            t = io.open('index.html', encoding='utf-8', newline='').read()
            E = C.load(t)
            have = {strip_q(tk.get('url')) for e in E for tk in e.get('tickets') or []}
            for e in E:
                sl = [tk for tk in plan.get(e['id']) or [] if tk['url'] not in have]
                if sl:
                    e['tickets'] = (e.get('tickets') or []) + sl
                    done.append(e['id'])
            s, end, _ = C.locate(t)
            t = t[:s] + C.dump(E, C.is_compact(t), '\r\n') + t[end:]
            io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
        finally:
            os.remove(LK)
        L.append('足した id: ' + ','.join(map(str, done)))
    io.open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:2]))
    print('→', OUT)
    if done:
        print('IDS=' + ','.join(map(str, done)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
