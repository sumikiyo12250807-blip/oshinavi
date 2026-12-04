# -*- coding: utf-8 -*-
"""gate_fany_slots の「カードにいて売り場の出演者にいない名前」を、カードの出演者から外す（2026-12-04 新設）。

  python tools/fix_fany_cast.py            # 下見（index.html は読むだけ）
  python tools/fix_fany_cast.py --apply    # 当てる（鍵 tmp/x1112/index.lock の中・CRLF を保つ）

  ・読むのは tmp/gate_fany_report.txt の「🆕カードにいて売り場の出演者にいない名前」の欄だけ（番人を回した直後に使う）
  ・外すのは番人が挙げた名前だけ。外したら出演者が空になるカードは触らずに報告（人が見る）
  ・外した名前は logs/removed_YYYY-MM-DD.md に売り場の URL と一緒に残す
  きっかけ＝12/4 抜き打ち 42827 シチュエーション大喜利（「生姜猫 カンサイ」が売り場から消えていた）
"""
import datetime
import io
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import compact_events as C  # noqa: E402

REPORT = os.path.join(ROOT, 'tmp', 'gate_fany_report.txt')
LK = os.path.join(ROOT, 'tmp', 'x1112', 'index.lock')
HEAD = 'カードにいて売り場の出演者にいない名前'


def parse():
    s = io.open(REPORT, encoding='utf-8').read()
    i = s.find(HEAD)
    if i < 0:
        return []
    j = s.find('\n=== ', i + 1)
    part = s[i:j if j > 0 else len(s)]
    out = []
    for m in re.finditer(r'--- event/detail/(\d+)\s+id(\d+)[^\n]*\n\s+売り場にいない: ([^\n]+)', part):
        out.append((m.group(1), int(m.group(2)), [x.strip() for x in m.group(3).split(' / ') if x.strip()]))
    return out


def main():
    apply = '--apply' in sys.argv
    todo = parse()
    print('番人の報告から %d件' % len(todo))
    if not todo:
        return 0
    if apply:
        while True:
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, b'fix_fany_cast'); os.close(fd); break
            except FileExistsError:
                time.sleep(10)
    try:
        path = os.path.join(ROOT, 'index.html')
        text = io.open(path, encoding='utf-8', newline='').read()
        E = C.load(text)
        by = {e['id']: e for e in E}
        done, skip, log = 0, [], []
        for fid, eid, names in todo:
            e = by.get(eid)
            if not e:
                skip.append((eid, 'カードが無い')); continue
            cur = [x for x in (e.get('artist') or '').split('／') if x.strip()]
            new = [x for x in cur if x.strip() not in names]
            if not new:
                skip.append((eid, '外すと出演者が空になる')); continue
            if new == cur:
                continue
            print('id%d %s\n   外す: %s\n   残る: %s' % (eid, (e.get('name') or '')[:40], ' / '.join(names), '／'.join(new)))
            e['artist'] = '／'.join(new)
            done += 1
            log.append('- id=%d %s の出演者から「%s」を外した＝FANY の出演の欄・公演名・説明のどこにも無い（gate_fany_slots）\n  - https://ticket.fany.lol/event/detail/%s\n'
                       % (eid, e.get('name'), '／'.join(names), fid))
        for eid, why in skip:
            print('触らない id%d：%s' % (eid, why))
        print('直すカード %d' % done)
        if apply and done:
            s, end, _ = C.locate(text)
            text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
            io.open(path, 'w', encoding='utf-8', newline='').write(text)
            io.open(os.path.join(ROOT, 'logs', 'removed_%s.md' % datetime.date.today().isoformat()), 'a', encoding='utf-8').write(''.join(log))
            print('当てた')
    finally:
        if apply:
            os.remove(LK)
    return 0


if __name__ == '__main__':
    sys.exit(main())
