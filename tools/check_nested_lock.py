# -*- coding: utf-8 -*-
"""鍵（tmp/x1112/index.lock）の入れ子の番人。

2026-12-08（commit.py を鍵の中で呼んで2時間半止まった）・2026-12-19（left18 が鍵を持ったまま
add_eplus_tour_shows を呼び、道具が同じ鍵を待って 05:1x から朝まで止まった＝夜の集め0件）。

使い方: python tools/check_nested_lock.py <script.py>
  そのスクリプトの中で「鍵を取ってから外すまで」の間に、自分でも鍵を取る道具
  （本文に index.lock と O_EXCL を持つ .py＝commit.py・add_eplus_tour_shows など）を呼んでいたら exit 1。
  番人 .claude/hooks/no_expansion_guard.py が `python <x.py>` を走らせる前にこれを呼ぶ。
"""
import io, os, re, sys

ROOT = 'C:/Users/user/oshinavi'
_cache = {}


def self_locks(path):
    p = os.path.join(ROOT, path) if not os.path.isabs(path) else path
    if p in _cache:
        return _cache[p]
    try:
        s = io.open(p, encoding='utf-8', errors='replace').read()
    except Exception:
        _cache[p] = False
        return False
    v = 'index.lock' in s and 'O_EXCL' in s
    _cache[p] = v
    return v


def lock_opt_in(path):
    """鍵を --lock <path> で渡された時だけ取る道具か（12/19 prepush の fill_venue_from_slots を誤って止めた）"""
    p = os.path.join(ROOT, path) if not os.path.isabs(path) else path
    try:
        s = io.open(p, encoding='utf-8', errors='replace').read()
    except Exception:
        return False
    return "sys.argv.index('--lock')" in s and "if '--lock' in sys.argv else None" in s


def check(path):
    s = io.open(path, encoding='utf-8', errors='replace').read()
    bad = []
    depth = 0
    skip_ind = None   # 鍵を取る・外す関数（def lock など）の中身は数えない
    for n, line in enumerate(s.splitlines(), 1):
        code = line.split('#', 1)[0]
        ind = len(code) - len(code.lstrip())
        if skip_ind is not None:
            if code.strip() and ind <= skip_ind:
                skip_ind = None
            else:
                continue
        dm = re.match(r'(\s*)def\s+(\w+)', code)
        if dm:
            if 'lock' in dm.group(2).lower():
                skip_ind = len(dm.group(1))
            continue
        if '--in-lock' in code or '--nolock' in code:   # 鍵の中で呼ばれる前提の印を付けた呼び方（fold_fany_lv・prepush の中の --nolock など）
            continue
        if re.search(r'(?<![\w.])lock\(', code) or re.search(r'os\.open\(\s*LK\b', code):
            depth += 1
            continue
        if re.search(r'(?<![\w.])unlock\(', code) or re.search(r'os\.remove\(\s*LK\b', code):
            depth = max(0, depth - 1)
            continue
        if depth <= 0:
            continue
        for m in re.finditer(r"""['"]((?:tools|tmp)/[\w./-]+\.py)['"]""", code):
            callee = m.group(1)
            if os.path.normpath(callee) == os.path.normpath(os.path.relpath(path, ROOT)):
                continue
            if self_locks(callee) and not (lock_opt_in(callee) and '--lock' not in code):   # --lock を渡した時だけ鍵を取る道具（fill_venue_from_slots）は、渡していなければ入れ子にならない
                bad.append((n, callee, line.strip()[:120]))
    return bad


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 0
    bad = check(sys.argv[1])
    for n, c, l in bad:
        print('🚨 %s:%d 鍵を持ったまま、自分でも鍵を取る %s を呼んでいる＝固まる（鍵の外で呼ぶ）\n    %s' % (sys.argv[1], n, c, l))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
