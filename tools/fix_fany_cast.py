# -*- coding: utf-8 -*-
"""吉本（FANY）：カードの出演者を、売り場のいまの出演者にそろえる（2027-01-02 おっちゃんの抜き打ち 74939 から）。

カードを作ったあとに売り場で出演者が発表・変更されても、枠を直す道具（heal_fany）は出演者を見ていなかった
＝「出演者多数」「NMB48」だけ・降りた人が残ったまま、が100枚以上あった。
- 対応は公演ごとの申込ページ（/reception/<売り方>/<公演>）の公演番号だけ。公演名では対応しない（同じ案内ページに別の日が並ぶ）
- 元データ＝その日の番人が集めた tmp/fany_gate_MMDD.json。その日の分が無ければ何もしない（古い出演者で上書きしない）
- 売り場の欄が空・公演名だけ・区切りが読めない・名前が短くなるだけの時は触らず「手で見る」に出す

  python tools/fix_fany_cast.py            # 下見
  python tools/fix_fany_cast.py --apply [--nolock]
  python tools/fix_fany_cast.py --selftest
"""
import datetime, io, json, os, re, sys, time, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, R + 'tools')
import build_fany_entries as B, compact_events as C
TAIL = r'[\s　]*(ほか|他)(?=[／/、]|$)'
def names(s):
    s = re.sub(TAIL, '', unicodedata.normalize('NFKC', s)); s = re.sub(r'\([^)]*\)|「[^」]*」|『[^』]*』', '', s)
    return {y for y in (re.sub(r'^.*:', '', re.sub(r'\s+', '', x)) for x in re.split(r'[/、,]', s)) if y and y not in ('他', 'ほか')}
def decide(card, shop, title=''):
    """→ (新しい出演者 or None, わけ)"""
    shop = re.sub(r'／{2,}', '／', re.sub(TAIL, '', shop)).strip('／ 　'); A, K = names(shop), names(card)
    if not A or names(title) == A or shop == title or A == K: return None, ''
    gone, new = K - A, A - K
    if '　' in shop or '決まり次第' in shop or '未定' in shop or any('より' in x and '名' in x for x in A) or any(len(x) > 40 for x in new): return None, '手'
    if any(n != g and n in g for n in new for g in gone): return None, '手'      # 「女と男 市川」→「女と男」のように短くなるだけ
    if any(len(g) > 1 and g in re.sub(r'\s+', '', unicodedata.normalize('NFKC', title)) for g in gone): return None, '手'   # 公演名に書いてある人が消える＝売り場の欄の方が別の日と入れ替わっている（59721・59722）
    g = re.match(r'(NMB48|AKB48|SKE48|HKT48|NGT48|STU48)(?=／|$)', card)            # グループ名は残す（検索とマイ推しのため）
    if g and g[1] not in A:
        shop = g[1] + '／' + shop; A = names(shop)
        if A == K: return None, ''
    if len(A) < 2 or (len(A) < 4 and len(A) < len(K)): return None, '手'
    return shop, '直'
def selftest():
    assert decide('A／B／C／D', 'A／B／C／E')[0] == 'A／B／C／E'
    assert decide('A／B／C　ほか', 'A／B／C／他') == (None, '')
    assert decide('NMB48', '山口／中川／竹田／泉')[0] == 'NMB48／山口／中川／竹田／泉'
    assert decide('NMB48／山口／中川', '山口／中川') == (None, '')
    assert decide('女と男 市川／A／B／C', '女と男／A／B／C') == (None, '手')
    assert decide('A／B／C／D', 'A') == (None, '手')
    assert decide('出演者多数', 'A／B　C／D／E／F') == (None, '手')
    assert decide('A／B／C', 'A／B／C／D')[0] == 'A／B／C／D'
    assert decide('大王／幸のとり', '愛凛冴／イチゴ', 'ツーマン～大王×幸のとり～') == (None, '手')
    print('selftest OK')
def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if '--selftest' in sys.argv: return selftest()
    d = datetime.date.today(); f = R + 'tmp/fany_gate_%s.json' % d.strftime('%m%d')
    if not os.path.exists(f) or datetime.date.fromtimestamp(os.path.getmtime(f)) != d: print('今日の吉本の元データが無い＝何もしない', f); return
    P = {}
    for p in json.load(io.open(f, encoding='utf-8'))['performances']:
        for x in p.get('performance_sales') or []:
            m = re.search(r'/reception/\d+/(\d+)', x.get('destination_url') or '')
            if m: P[m.group(1)] = p
    AP = '--apply' in sys.argv; LK = R + 'tmp/x1112/index.lock'; lock = AP and '--nolock' not in sys.argv
    if lock:
        for _ in range(120):
            try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_fany_cast'); os.close(fd); break
            except FileExistsError: time.sleep(5)
        else: sys.exit('鍵が空かない')
    try:
        s = io.open(R + 'index.html', encoding='utf-8', newline='').read(); E = C.load(s); n = 0; hand = []; out = []
        for e in E:
            if not e['links'].get('fany') or e['date'] < d.isoformat(): continue
            ks = {m.group(1) for t in e['tickets'] for m in [re.search(r'/reception/\d+/(\d+)', t.get('url') or '')] if m} & set(P)
            if len(ks) != 1: continue
            p = P[ks.pop()]
            h = re.findall(r'(\d{1,2}:\d{2})開演', e['dateLabel']); v = str(p.get('start_time') or '')   # 🆕開演時刻も売り場のいまの時刻に（1/2 実測：5枚が変わっていた）
            if len(h) == 1 and '／' not in e['dateLabel'] and re.fullmatch(r'\d{6}', v) and h[0].zfill(5) != v[:2] + ':' + v[2:4]:
                n += 1; out.append('%d %s | 開演 %s → %s:%s' % (e['id'], e['name'][:30], h[0], v[:2], v[2:4])); e['dateLabel'] = e['dateLabel'].replace(h[0] + '開演', v[:2] + ':' + v[2:4] + '開演')
            if not (p.get('performer_detail') or '').strip(): continue
            a, why = decide(e['artist'], B.artist_of(p), e['name'])
            if why == '手': hand.append('%d %s | カード %s | 売り場 %s' % (e['id'], e['name'][:30], e['artist'][:80], B.artist_of(p)[:80]))
            if a:
                n += 1; A, K = names(a), names(e['artist']); out.append('%d %s %s | 消 %s | 増 %s' % (e['id'], e['date'], e['name'][:26], '・'.join(sorted(K - A))[:80], '・'.join(sorted(A - K))[:160])); e['artist'] = a
        io.open(R + 'tmp/fany_cast.txt', 'w', encoding='utf-8').write('\n'.join(out + ['--- 手で見る ---'] + hand))
        print('吉本の出演者：直す', n, '手で見る', len(hand), '／対応した公演', len(P), '→ tmp/fany_cast.txt')
        if AP and n:
            a, b, _ = C.locate(s); nl = '\r\n' if '\r\n' in s[:5000] else '\n'; s = s[:a] + C.dump(E, C.is_compact(s), nl) + s[b:]; assert s.count('\r\r\n') == 0
            io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(s); print('書いた')
    finally:
        if lock: os.remove(LK)
if __name__ == '__main__': main()
