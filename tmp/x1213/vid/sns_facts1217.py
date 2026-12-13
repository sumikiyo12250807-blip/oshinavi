# -*- coding: utf-8 -*-
# 12/17 の2本の動画が字幕で流している発売の行（rows_pick.json）と長さを数える＝説明文の件数・時刻の幅・先行の数の元
import io, json, subprocess, re
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
V = 'C:/Users/user/oshinavi/tmp/video/'
out = io.open('C:/Users/user/oshinavi/tmp/x1213/vid/sns_facts1217.txt', 'w', encoding='utf-8')
for k, kind in (('o', 'owarai'), ('p', 'jpop')):
    rp = json.load(io.open(V + 'matome1217%s/rows_pick.json' % k, encoding='utf-8'))
    rows = rp if isinstance(rp, list) else rp.get('rows', rp)
    out.write('== %s 型=%s 件数=%d\n' % (kind, type(rp).__name__, len(rows)))
    for r in rows:
        out.write('  %s\n' % json.dumps(r, ensure_ascii=False)[:220])
    for suf in ('', '_x'):
        mp = 'C:/Users/user/Downloads/oshinavi_1217_%s_matome%s.mp4' % (kind, suf)
        info = subprocess.run([FF, '-i', mp], capture_output=True, text=True, errors='replace').stderr
        m = re.search(r'Duration: ([\d:.]+)', info)
        v = re.search(r'Video: .*?(\d{3,4}x\d{3,4})', info)
        out.write('  %s 長さ %s 大きさ %s\n' % (suf or '大', m.group(1) if m else '?', v.group(1) if v else '?'))
out.close()
print('ok')
