# -*- coding: utf-8 -*-
# 3本の禁止語・アドレスの形・字数（先頭4行を除く）を機械で見る
import io, re
D = 'C:/Users/user/oshinavi/tmp/x1130/art30/'
BAD = r'未就学|歳未満|歳以上有料|手数料|身分証|本人確認|電子チケット|スマチケ|発券|学生証|お支払|クレカ|会員登録|手帳|ぶん|の分|撮影|録音|結成|脱退|退団|デビュー|ローチケ|ローソン|ですって|見つからな|未発表'
for k in ('shimazuaya', 'hanzakiyoshiko', 'takechiyo'):
    t = io.open(D + k + '.md', encoding='utf-8').read()
    body = '\n'.join(t.splitlines()[5:])
    bad = re.findall(BAD, t)
    at = re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', t)
    print(k, '字数', len(body.replace('\n', '')), '禁止語', bad, 'アドレスの形', len(at))
s = io.open(D + 'sources.md', encoding='utf-8').read()
print('sources アドレスの形', len(re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', s)))
