# -*- coding: utf-8 -*-
"""heal_started_others.py — 発売時刻を過ぎたのに「M/D HH:MM発売」のまま締切が無い TicketDive・TIGET の枠を、売り場から取り直す。

2026-12-27 昼に見つけた穴：前の晩 20:00〜22:45 に発売した TicketDive 16枚が、締切も売り切れの印も無いまま昼の公開に乗るところだった。
  昼の便の締切の取り込みは ぴあ と e+ だけ・gate_today_started も ぴあ と e+ だけを見ていた。
使い方:
  python tools/heal_started_others.py            … 数えるだけ
  python tools/heal_started_others.py --apply    … 鍵を取って heal_ticketdive／heal_tiget を回し、詰め直して、もう一度数える
  （鍵 tmp/x1112/index.lock を持ったまま呼ばない・FANY は受付が次々に変わるので heal_fany の側で直す＝ここでは件数だけ出す）
"""
import collections
import datetime
import io
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'tools')
sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C

LK = 'tmp/x1112/index.lock'
HOSTS = (('ticketdive.com', 'ticketdive'), ('tiget.net', 'tiget'), ('ticket.fany.lol', 'fany'))
TOOL = {'ticketdive': 'tools/heal_ticketdive.py', 'tiget': 'tools/heal_tiget.py'}
FORM = re.compile(r'(\d{1,2}):(\d{2})\s*発売\s*$')
# 12/27 抜き打ち 68378 Yeti Acoustic＝TIGET は発売前に「M/D HH:MM発売〜公演日」で組む。発売したあと売り場に出る本当の締切（1/28 23:59）と
#   ずれたままになる → 発売時刻を過ぎた TIGET のこの形も取り直す（取り直すと「〜締切」の形に変わる）
FORM_TIGET = re.compile(r'(\d{1,2}):(\d{2})\s*発売\s*(?:〜.*)?$')


def started(E, now):
    out = collections.defaultdict(list)
    for e in E:
        if (e.get('date') or '') < now.date().isoformat():
            continue
        for t in e.get('tickets') or []:
            m = (FORM_TIGET if 'tiget.net' in (t.get('url') or '') else FORM).search(t.get('type') or '')
            if not m or t.get('soldout') or not t.get('startDate') or (t.get('date') or '') < now.date().isoformat():
                continue
            if '%sT%02d:%s' % (t['startDate'], int(m.group(1)), m.group(2)) > now.strftime('%Y-%m-%dT%H:%M'):
                continue
            for h, k in HOSTS:
                if h in (t.get('url') or ''):
                    out[k].append((e['id'], t['type']))
    return out


def load():
    return C.load(io.open('index.html', encoding='utf-8', newline='').read())


def show(tag, S):
    print(tag, {k: '%d枚%d枠' % (len({i for i, _ in v}), len(v)) for k, v in S.items()} or '0')


def main():
    now = datetime.datetime.now()
    S = started(load(), now)
    show('発売時刻を過ぎて締切の無い枠', S)
    if '--apply' in sys.argv:
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        for k, tool in TOOL.items():
            ids = ','.join(map(str, sorted({i for i, _ in S.get(k, [])})))
            if not ids:
                continue
            while True:
                try:
                    fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                    os.write(fd, b'heal_started_others')
                    os.close(fd)
                    break
                except FileExistsError:
                    time.sleep(10)
            try:
                # 鍵を待つ間に別の回が直していることがある＝鍵を取ってから数え直す
                ids = ','.join(map(str, sorted({i for i, _ in started(load(), now).get(k, [])})))
                if not ids:
                    continue
                r = subprocess.run([sys.executable, tool, '--ids', ids, '--apply'], env=env)
                c = subprocess.run([sys.executable, 'tools/compact_events.py', '--apply'], env=env, stdout=subprocess.DEVNULL)
                print(tool, 'rc', r.returncode, '詰め直し rc', c.returncode)
            finally:
                os.remove(LK)
        S = started(load(), now)
        show('取り直したあと', S)
    for k, v in S.items():
        for i, t in v[:20]:
            print('  %s id=%s %s' % (k, i, t))
        if len(v) > 20:
            print('  %s …ほか %d枠' % (k, len(v) - 20))
    return 1 if any(S.get(k) for k in TOOL) else 0


if __name__ == '__main__':
    sys.exit(main())
