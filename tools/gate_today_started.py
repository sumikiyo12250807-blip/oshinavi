# -*- coding: utf-8 -*-
"""昼の便の番人：今日発売で、発売時刻を過ぎたのに「M/D HH:MM発売」のまま（＝締切が入っていない）ぴあ・e+ の枠を数える。

2026-11-29 抜き打ちの合間に見つけた 37764 在日ファンク＝東京の枠に飛び先が無く、
ヒールはカードの links.pia（大阪の別ページ）だけを見て締切を入れられなかった。
昼の道具は「今日発売のまま残り pia 4」と件数だけ書いて通していた（件数だけの網＝番人ではない）。

使い方: python tools/gate_today_started.py [--date YYYY-MM-DD] [--now HH:MM]
  exit 1＝発売時刻を過ぎた枠が残っている（id・枠・飛び先を出す）／0＝なし
  TicketDive・TIGET などは締切を最初から持つので見ない（ぴあ・e+ だけ）
"""
import io, os, re, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compact_events as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
now = datetime.datetime.now()
T = args[args.index('--date') + 1] if '--date' in args else now.strftime('%Y-%m-%d')
NOW = args[args.index('--now') + 1] if '--now' in args else now.strftime('%H:%M')
nh, nm = map(int, NOW.split(':'))

if '--rev' in args:  # 試し用：git の前の版で回す（例 --rev e4a4167~1）
    import subprocess
    src = subprocess.run(['git', '-C', ROOT, 'show', args[args.index('--rev') + 1] + ':index.html'], capture_output=True).stdout.decode('utf-8')
else:
    src = io.open(os.path.join(ROOT, 'index.html'), encoding='utf-8', newline='').read()
E = C.load(src)
bad = []
for e in E:
    for t in e.get('tickets') or []:
        if t.get('startDate') != T or t.get('soldout'):
            continue
        m = re.search(r'(\d{1,2}):(\d{2})発売$', t.get('type') or '')
        if not m:
            continue
        if (int(m.group(1)), int(m.group(2))) > (nh, nm):
            continue
        # 締切がもう入っている枠（date が今日より先）は、受付名に「発売」が残っていても画面は「〜M/D」で出る
        if (t.get('date') or '') != T:
            continue
        # 公演が今日の当日券は、締切＝今日で正しい
        md = '%d/%d' % (int(T[5:7]), int(T[8:10]))
        if re.search(r'（[^）]*(?<![\d/])%s(?![\d])[^）]*公演）' % re.escape(md), t.get('type') or '') and 'R9年' not in (t.get('type') or ''):
            continue
        u = t.get('url') or ''
        lk = e.get('links') or {}
        v = 'pia' if 'pia.jp' in u else 'eplus' if 'eplus.jp' in u else ''
        if not v and not u:
            v = 'pia(リンク)' if lk.get('pia') else 'eplus(リンク)' if lk.get('eplus') else ''
        if not v:
            continue
        bad.append((e['id'], e.get('name') or '', t.get('type'), t.get('date'), v, u or '（枠に飛び先なし）'))

print('今日 %s %s 時点で、発売時刻を過ぎたのに締切の無いぴあ・e+ の枠：%d' % (T, NOW, len(bad)))
for b in bad:
    print('  🚨 id=%s %s ｜ %s ｜ date=%s ｜ %s ｜ %s' % b)
sys.exit(1 if bad else 0)
