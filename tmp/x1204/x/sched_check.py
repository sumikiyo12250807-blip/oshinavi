# -*- coding: utf-8 -*-
# 18:47 予約の締め：予約一覧に出た頭の文が、すちこの OK の文（post/*.txt＝指紋 post_hash.txt）の頭と同じかを見る
import io, re, hashlib
D = 'C:/Users/user/oshinavi/tmp/x1204/x/'
seen = {
 'mat01': '明日発売のスポーツと舞台、おでかけのまとめよ。\n新日本プロレスの大阪大会は、来年2/21(日)のATCホール Cホールの大会が、朝10時に一般発売なの。\n梶裕貴たちが出る「声優朗読劇フォアレーゼン ～おらが村の交',
 'mat02': '明日発売のお笑いと落語のまとめよ。\nマヂカルラブリーや囲碁将棋たちの大みそかのライブは、12/31(木)の大宮ラクーンよしもと劇場の公演が、朝10時に一般発売なの。\n山里亮太のトークライブ「山里亮太の140」は、来年1/16(土',
 'mat03': '明日発売のJ-POPとロック、アイドルのまとめよ。\nKis-My-Ft2は、12/25(金)と12/26(土)の京セラドーム大阪の公演が、お昼12時に一般発売なの。\n岡崎体育は、来年3/22(月)の大阪城ホールの公演が、朝10時に一般発売',
 'mat04': '明日発売のクラシックと演歌、ジャズのまとめよ。\nサントリーホールの40周年を記念した、五嶋みどりの『コンチェルト・マチネ』は、来年1/10(日)の公演が朝10時に一般発売なの。\n熊川哲也 K-BALLET TOKYOの『海賊',
 'shu01': '明日の朝10時に一般発売になる、「山里亮',
}
H = {}
for l in io.open(D + 'post_hash.txt', encoding='utf-8'):
    p = l.split()
    if p:
        H[p[0].replace('.txt', '')] = p[1]
out = []
for k, v in seen.items():
    t = io.open(D + 'post/%s.txt' % k, encoding='utf-8').read()
    h = hashlib.sha256(re.sub(r'\s', '', t).encode('utf-8')).hexdigest()
    a = re.sub(r'\s', '', t)
    b = re.sub(r'\s', '', v)
    out.append('%s 指紋%s 頭の一致=%s' % (k, 'OK' if h == H.get(k) else 'ちがう', b in a))
io.open(D + 'sched_check.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
