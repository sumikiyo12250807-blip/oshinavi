# X のフォロワーの記録の最後の15件と、12月の日報らしいファイルを並べる
import io, json, glob, os
d = json.load(io.open('C:/Users/user/oshinavi/tmp/x_media_log.json', encoding='utf-8'))
for r in d['_followers'][-15:]:
    print(r.get('date'), r.get('count'), str(r.get('src', ''))[:70])
print('--- 12月の日報・数字のファイル')
for p in sorted(glob.glob('C:/Users/user/oshinavi/tmp/x12*/**/*', recursive=True)):
    b = os.path.basename(p)
    if any(k in b for k in ('nippo', 'numbers', 'report_x', 'x_analysis', 'site_', 'daily_num', 'tt_', 'ig_')):
        print(p[len('C:/Users/user/oshinavi/'):], os.path.getsize(p))
