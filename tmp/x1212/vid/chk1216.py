import json, datetime, subprocess, re, sys
sys.stdout.reconfigure(encoding='utf-8')
print(datetime.date(2026,12,16).strftime('%a'))
try:
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    for n in ['owarai','jpop']:
        p = r'C:\Users\user\Downloads\oshinavi_1216_%s_matome.mp4' % n
        r = subprocess.run([ff,'-i',p],capture_output=True,text=True)
        m = re.search(r'Duration: (\S+),', r.stderr)
        print(n, m.group(1) if m else r.stderr[-200:])
except Exception as e:
    print('ffmpeg err', e)
for d in ['matome1216o','matome1216p']:
    j = json.load(open(r'C:\Users\user\oshinavi\tmp\video\%s\rows_pick.json' % d, encoding='utf-8'))
    rows = j['rows'] if isinstance(j, dict) else j
    print(d, len(rows))
    for r in rows:
        print(json.dumps(r, ensure_ascii=False))
