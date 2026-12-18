# 12月の日報から サイト（GA4・Search Console）と YouTube・TikTok・インスタの行を拾う
import io, glob
for p in sorted(glob.glob('C:/Users/user/oshinavi/tmp/x12*/numbers_12*.md')):
    for l in io.open(p, encoding='utf-8'):
        if l.startswith('- GA4') or l.startswith('- Search Console') or l.startswith('- 登録者') or 'TikTok' in l[:12] or 'インスタ' in l[:10] or '収益' in l:
            print(p[-8:-3], l.strip()[:200])
