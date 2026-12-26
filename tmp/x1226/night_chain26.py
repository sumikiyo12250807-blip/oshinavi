# -*- coding: utf-8 -*-
# 12/26 夜の便＋夜通しの鎖（全部1本ずつ・commit だけ＝push は 20:00 に済み・明日の昼まで押さない）
#  昨夜の鎖は fix_gt2.done を待っていた＝今夜は待つものなし（鍵は無い・pm12 は 21:07 に終わった）
#  昨夜入れなかった overnight（e+）とこくちーずを戻す（楽天が先・こくちーずは最後）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open('tmp/x1226/night_chain26.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
D = 'tmp/x1226/'
# 🆕12/15夜 けさ 06:42 に止められて Bリーグ・CoRich に行けず松竹も入れていない＝night_more26（松竹〜Bリーグ・CoRich）を 0:30 の一番先に
# 🆕12/26 夜 night_1226（今日発売のぴあの取り直し）も売り場を叩く＝0:30 の待ちを一番先に／昼に止められた残り left16（e+ 公演の抜け・ぴあの見直し）を night_more のあとに
# 🆕12/26 18:5x left16 は昨夜で済み＝外した。e+ 公演の抜けを足す tour_add17.py（裏・0:30 から e+）が終わるまで、e+ を使う段（集め以降）を待たせる（503）
# 🆕12/26 20:3x 今夜は left18 が無い＝外した（昼の残りは済んだ）
# 🆕12/26 20:5x tour_add17 は昨夜済み＝待ちを外した。昼に止められた残り left18（e+ 公演の抜け・ぴあの見直し 組・全体の隠れ枠ヒール）を night_1226 の直後に
# 🆕12/26 21:xx 待っている間に鎖も tour_add23 もメモリ不足で止められた（2本並び）＝tour_add23 を鎖の1段に入れて1本にした
# （旧）12/26 20:4x 今夜は tour_add23（tmp/x1226/day・0:30 から e+ 公演の抜け17件）がある＝e+ を使う段（集め以降）の前で、そのおわりを待つ（503・最大3時間）
L = [(D, 'night_1226.py', []), (D, 'after_tour_go.py', []), (D, 'night_more26.py', []), (D, 'night_extra26.py', ['rakuten']), (D, 'zero_night26.py', []),
     (D, 'night_collect26.py', []), (D, 'night_onsale26.py', []), (D, 'overnight_1226.py', []),
     (D, 'night_fany26.py', []), (D, 'pref26n.py', []), (D, 'night_extra26.py', ['kokuchpro']), (D, 'rest26.py', [])]
import datetime as _dt
for D, f, a in L:
    if D == 'WAIT':
        _lim = time.time() + 3 * 3600
        while time.time() < _lim and not (os.path.exists('tmp/x1226/day/tour_add23.txt') and 'おわり' in io.open('tmp/x1226/day/tour_add23.txt', encoding='utf-8').read()):
            time.sleep(60)
        W('tour_add23 のおわりを待った'); continue
    if f == 'night_1226.py':   # 売り場を叩くのは 0:30 から（12/5・12/26 すちこ「夜中か平日の昼間」）
        _n = _dt.datetime.now()
        _go = _dt.datetime.combine(_n.date() + _dt.timedelta(days=1 if _n.hour >= 12 else 0), _dt.time(0, 30))
        if _go > _n:
            W('0:30 まで待つ（night_more26 の前）')
            time.sleep((_go - _n).total_seconds())
    cd = D + f.replace('.py', ('_' + '_'.join(a) if a else '') + '.cdone')
    if os.path.exists(cd):
        W(D + f + ' ' + ' '.join(a) + ' 済み＝飛ばす'); continue
    W(D + f + ' ' + ' '.join(a) + ' 開始')
    r = subprocess.run([sys.executable, D + f] + a, env=env)
    W(D + f + ' ' + ' '.join(a) + ' rc=%d' % r.returncode)
    open(cd, 'w').write(str(r.returncode))
open('tmp/x1226/night_chain26.done', 'w').write('done')
W('おわり')
