# -*- coding: utf-8 -*-
# 12/18 の2本の動画が字幕で流している発売の行（rows_pick.json）と長さを数える＝説明文の件数・時刻の幅・先行の数の元
import io, json, subprocess, re, os, glob
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
V = 'C:/Users/user/oshinavi/tmp/video/'
os.makedirs('C:/Users/user/oshinavi/tmp/x1214/vid', exist_ok=True)
out = io.open('C:/Users/user/oshinavi/tmp/x1214/vid/sns_facts1218.txt', 'w', encoding='utf-8')
for k, kind in (('o', 'owarai'), ('p', 'jpop')):
    D = V + 'matome1218%s/' % k
    out.write('== %s ファイル %s\n' % (kind, ' '.join(sorted(os.path.basename(x) for x in glob.glob(D + '*')))[:600]))
    if os.path.isdir(D + 'poses'):
        out.write('  poses %s\n' % ' '.join(sorted(os.listdir(D + 'poses')))[:400])
    rp = json.load(io.open(D + 'rows_pick.json', encoding='utf-8'))
    rows = rp if isinstance(rp, list) else rp.get('rows', rp)
    out.write('  件数=%d\n' % len(rows))
    for r in rows:
        out.write('  %s\n' % json.dumps(r, ensure_ascii=False)[:220])
    for suf in ('', '_x'):
        mp = 'C:/Users/user/Downloads/oshinavi_1218_%s_matome%s.mp4' % (kind, suf)
        info = subprocess.run([FF, '-i', mp], capture_output=True, text=True, errors='replace').stderr
        m = re.search(r'Duration: ([\d:.]+)', info)
        v = re.search(r'Video: .*?(\d{3,4}x\d{3,4})', info)
        out.write('  %s 長さ %s 大きさ %s %.1fMB\n' % (suf or '大', m.group(1) if m else '?', v.group(1) if v else '?', os.path.getsize(mp) / 1048576))
out.close()
print('ok')
