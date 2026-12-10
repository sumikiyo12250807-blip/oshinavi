# -*- coding: utf-8 -*-
# X に付ける動画の番人（2026-11-18 夜 J-POP 11/20 の動画を 11/19 発売の投稿に付けた取り違えから）
#   使い方: python tools/check_x_video.py <投稿.txt> <動画.mp4> [<投稿.txt> <動画.mp4> ...]
#   投稿の1行目「"MM/DDチケット発売"」の MM/DD と、動画のファイル名 oshinavi_MMDD_... の MMDD が同じか見る。
#   1組でもずれたら exit 1（その動画は付けない）。
import io, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
a = sys.argv[1:]
if not a or len(a) % 2:
    print('使い方: check_x_video.py <投稿.txt> <動画.mp4> ...'); sys.exit(2)
bad = 0
for post, vid in zip(a[0::2], a[1::2]):
    head = io.open(post, encoding='utf-8').read()[:200]
    # 12/10〜 「明日の発売メモ」の形は1行目が【明日12/11(金)発売｜…】
    m = re.search(r'(\d{1,2})/(\d{1,2})チケット発売', head) or re.search(r'(\d{1,2})/(\d{1,2})\([^)]*\)発売', head)
    v = re.search(r'oshinavi_(\d{2})(\d{2})_', os.path.basename(vid))
    if not m or not v:
        print('❓ 読めない %s %s' % (os.path.basename(post), os.path.basename(vid))); bad += 1; continue
    pd = '%02d%02d' % (int(m.group(1)), int(m.group(2)))
    vd = v.group(1) + v.group(2)
    ok = pd == vd
    bad += not ok
    print('%s %s（%s発売）← %s（%s）' % ('✅' if ok else '🚨ずれ', os.path.basename(post), pd, os.path.basename(vid), vd))
sys.exit(1 if bad else 0)
