# -*- coding: utf-8 -*-
"""ぴあの見直し（tools/pia_soldout_sweep.py）が抜けた日を知らせる番人（2026-12-25 新設）。

きっかけ＝12/25 の抜き打ち：55335 COOLS と 55684 トロカデロの受付中の先行が無く、3475 キュウソネコカミ 岡山の
売り切れの印も無かった。見直しが 12/23・12/24 と抜けていた。
.claude/hooks/pia_sweep_guard.py は Bash で打つ git push しか見ない＝便の道具（noon*.py ほか）が中から push すると鳴らない。
→ prepush から毎回呼ぶ。昨日までの7日で、記録が最後（「## 読めなかった」の段）まで無い日を並べる。
  python tools/gate_sweep_missed.py      終了コード 0＝抜けなし / 1＝抜けあり（取り返すコマンドを出す）
"""
import datetime
import io
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def finished(d):
    p = os.path.join(ROOT, 'logs', 'pia_sweep_%s.md' % d.isoformat())
    try:
        return '## 読めなかった' in io.open(p, encoding='utf-8').read()
    except OSError:
        return False


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    today = datetime.date.today()
    miss = [d for d in (today - datetime.timedelta(days=k) for k in range(1, 8)) if not finished(d)]
    # 見る日は3日ごと＝同じ組（日付の差が3の倍数）の新しい日が終わっていれば、古い抜けは取り返したのと同じ
    miss = [d for d in miss if not any(finished(d + datetime.timedelta(days=k)) for k in (3, 6))]
    if not miss:
        print('ぴあの見直し 抜けた日なし')
        return 0
    print('🚨 ぴあの見直しが抜けた日 %d：%s' % (len(miss), '・'.join(d.strftime('%m/%d') for d in miss)))
    for d in miss:
        print('  取り返す＝python tools/pia_soldout_sweep.py --asof %s --apply --resume' % d.isoformat())
    return 1


if __name__ == '__main__':
    sys.exit(main())
