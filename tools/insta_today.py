# -*- coding: utf-8 -*-
"""Downloads/00_今日のインスタ用/ に、その日の分だけ（動画・表紙・文）を写す＝python tools/insta_today.py 41 42
12/27 すちこ「小さいサイズのフォルダがいっぱいで探すのが大変よ」。
前の分は、インスタ用/ に同じ物が残っている時だけ外す（残っていない物は触らない）。"""
import filecmp, os, shutil, sys
SRC = 'C:/Users/user/Downloads/インスタ用/'; DST = 'C:/Users/user/Downloads/00_今日のインスタ用/'
nums = sys.argv[1:]
assert nums, '番号を渡す（例 41 42）'
pick = [n for n in sorted(os.listdir(SRC)) if n.split('_')[0] in nums]
for n in nums:
    e = {os.path.splitext(x)[1] for x in pick if x.split('_')[0] == n}
    assert e == {'.mp4', '.jpg', '.txt'}, (n, 'そろっていない', e)
os.makedirs(DST, exist_ok=True)
for n in os.listdir(DST):
    if n not in pick:
        if os.path.isfile(SRC + n) and filecmp.cmp(SRC + n, DST + n, shallow=False): os.remove(DST + n)
        else: print('触らずに残した', n)
for n in pick:
    shutil.copyfile(SRC + n, DST + n); print(n)
