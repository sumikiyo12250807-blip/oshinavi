# -*- coding: utf-8 -*-
"""夜の便＋夜通しの収集の道具を「前の晩の置き場」から「今夜の置き場」へ写す（日付だけ替える）。

  python tools/mk_night_auto.py            … 今日の日付で写す（tmp/x<昨日MMDD>/ → tmp/x<今日MMDD>/）
  python tools/mk_night_auto.py --check    … 今夜の鎖（tmp/x<MMDD>/night_chain<DD>.py）があるかだけ見る

写したら、すぐ `python -X utf8 tmp/x<MMDD>/night_chain<DD>.py` を run_in_background で1本回す
（鎖の頭の night_<YYMMDD> が 22:05 まで自分で待つ・収集は 0:30 から）＋ 02:37・05:17 の見回りを CronCreate。

## なぜ（2026-12-05 夜・12-06 夜の2晩続けて、すちこに「夜の収集が入ってないわよ」と言われた）
毎晩、前の晩の mk_nightXX.py を手で写す作りで、写すこと自体を忘れた。
＝日付を自分で計算して写す1本の道具にし、番人（.claude/hooks/alarm_guard.py ③）が 20:30 から鳴る。
"""
import datetime, io, os, re, sys
os.chdir('C:/Users/user/oshinavi')
now = datetime.datetime.now()
if now.hour < 5:
    now -= datetime.timedelta(days=1)          # 夜中に回したらその晩の日付
T0 = now.date()
Y0 = T0 - datetime.timedelta(days=1)
P0 = T0 - datetime.timedelta(days=2)
N0 = T0 + datetime.timedelta(days=1)
t, y, p = T0.strftime('%m%d'), Y0.strftime('%m%d'), P0.strftime('%m%d')
td, yd = T0.strftime('%d'), Y0.strftime('%d')
S, T = 'tmp/x%s/' % y, 'tmp/x%s/' % t
chain = T + 'night_chain%s.py' % td
if '--check' in sys.argv:
    print('ある' if os.path.exists(chain) else '無い', chain)
    sys.exit(0 if os.path.exists(chain) else 1)
os.makedirs(T, exist_ok=True)
BASES = ['night_%s' % '{}', 'push_pm', 'night_collect', 'night_onsale', 'overnight_%s' % '{}', 'night_fany', 'pref', 'night_chain', 'night_more', 'ov_night', 'corich', 'night_extra', 'zero_night']
M = {'night_%s.py' % Y0.strftime('%m%d'): 'night_%s.py' % t, 'overnight_%s.py' % y: 'overnight_%s.py' % t}
for k in ('push_pm', 'night_collect', 'night_onsale', 'night_fany', 'night_chain', 'night_more', 'ov_night', 'corich', 'night_extra', 'zero_night'):
    M['%s%s.py' % (k, yd)] = '%s%s.py' % (k, td)
M['pref%sn.py' % yd] = 'pref%sn.py' % td
# night_word の番号（前の晩の番号 N → 今夜 N+1・前の晩の state は tmp/x<昨日>/night_wordN/）
wn = None
for a in M:
    if os.path.exists(S + a):
        m = re.findall(r'night_word(\d+)', io.open(S + a, encoding='utf-8').read())
        if m:
            wn = max(int(x) for x in m) if wn is None else max(wn, max(int(x) for x in m))
md = lambda d: '%d/%d ' % (d.month, d.day)
log = []
for a, b in M.items():
    if not os.path.exists(S + a):
        log.append('%s 無い（飛ばす）' % a)
        continue
    if os.path.exists(T + b) and '--force' not in sys.argv and '--out' not in sys.argv:
        log.append('%s もうある（そのまま）' % b)
        continue
    s = io.open(S + a, encoding='utf-8').read()
    if wn is not None:
        s = s.replace('tmp/x%s/night_word%d/' % (p, wn - 1), '@@PREVWORD@@')
        s = s.replace('night_word%d' % wn, 'night_word%d' % (wn + 1))
    s = s.replace(S, T)
    s = s.replace('@@PREVWORD@@', 'tmp/x%s/night_word%d/' % (y, wn))   # 前の晩の state（S→T の後に戻す）
    KJ = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九',
          '二十', '二十一', '二十二', '二十三', '二十四', '二十五', '二十六', '二十七', '二十八', '二十九', '三十']
    for i in range(len(KJ) - 2, 0, -1):
        if '（%s周目）' % KJ[i] in s:
            s = s.replace('（%s周目）' % KJ[i], '（%s周目）' % KJ[i + 1]); break
    s = s.replace('fany_%sn' % y, 'fany_%sn' % t).replace("'--from', '%s'" % T0.isoformat(), "'--from', '%s'" % N0.isoformat())
    for pre in ('fany_built', 'fany_inject_dry', 'fany_inject_apply', 'night_fany'):
        s = s.replace('%s%s3' % (pre, yd[-1]), '%s%s3' % (pre, td[-1]))
    for k in ('night_collect', 'night_onsale', 'night_fany', 'night_chain', 'night_more', 'ov_night', 'corich', 'pref', 'push_pm', 'night_extra', 'zero_night'):
        s = s.replace(k + yd, k + td)
    s = s.replace('night_%s' % y, 'night_%s' % t).replace('overnight_%s' % y, 'overnight_%s' % t)
    for k in ('wait_noon', 'night', 'msg_night'):
        s = s.replace('%s%sp' % (k, yd), '%s%sp' % (k, td))
    s = s.replace("'night%s'" % yd, "'night%s'" % td)
    s = s.replace("'%s'" % Y0.isoformat(), "'%s'" % T0.isoformat()).replace(md(Y0), md(T0))
    # 🆕12/12 夜：待つ時刻が 22:05 以外（23:05 など）だと前の晩の日付のまま写り、待たずに走っていた＝時刻を問わず日付だけ替える
    s = re.sub(r'_dt\.datetime\(%d, %d, %d, (\d+), (\d+)\)' % (Y0.year, Y0.month, Y0.day),
               lambda m: '_dt.datetime(%d, %d, %d, %s, %s)' % (T0.year, T0.month, T0.day, m.group(1), m.group(2)), s)
    # 🆕12/12 夜：前の晩だけの「〜.done を待つ」が鎖に残ると今夜は永遠に待つ＝写した先に無い .done 待ちを知らせる
    for w in re.findall(r"while not os\.path\.exists\('(tmp/x%s/[^']+\.done)'\)" % t, s):
        if not os.path.exists(w) and not any(w.endswith(x) for x in ('night_collect%s.done' % td,)):
            log.append('⚠️ %s が %s を待っている（今夜は作られない印かも＝鎖を見直す）' % (b, w))
    if a.startswith('push_pm'):
        s = re.sub(r"msg = \('%s夜の push.*?\\n\\n'" % re.escape(md(T0)),
                   "msg = ('%s夜の push（今日2回目）＝昼の便・夜の便（今日発売のぴあの締切）・その日の直しと X 準備：prepush（畳み・会期・県・会場・欄・二重登録・今日発売の締切なし・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\\\\n\\\\n'" % md(T0), s, flags=re.S)
    left = re.findall(r'x%s/|%s|%s|night%sp' % (y, re.escape(md(Y0)), Y0.isoformat(), yd), s)
    left = [x for x in left if not x.startswith('x%s/night_word' % y)]
    log.append('%s → %s 残り %r' % (a, b, left))
    OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else T   # 試しは別の置き場へ
    io.open(OUT + b, 'w', encoding='utf-8').write(s)
io.open(T + 'mk_night_auto.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
print('鎖', chain, 'ある' if os.path.exists(chain) else '無い')
