# -*- coding: utf-8 -*-
# 3本の禁止語・アドレスの形・字数（先頭4行を除く）を機械で見る（x1201/art01/chk.py の形・引用の照合は書き手が生の写しで済ませた＝写しは消した）
import io, re, glob
D = 'C:/Users/user/oshinavi/tmp/x1202/art02/'
BAD = r'未就学|歳未満|歳以上有料|手数料|身分証|本人確認|電子チケット|スマチケ|発券|学生証|お支払|クレカ|会員登録|手帳|ぶん|の分|撮影|録音|結成|脱退|退団|デビュー|ローチケ|ローソン|ですって|見つからな|未発表'
out = []
for k in ('tendouyoshimi', 'nakamurakaho', 'yamasato140'):
    t = io.open(D + k + '.md', encoding='utf-8').read()
    body = '\n'.join(t.splitlines()[5:])
    out.append('%s 字数 %d 禁止語 %s アドレスの形 %d 先頭4行 %s' % (k, len(body.replace('\n', '')), re.findall(BAD, t), len(re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', t)), t.splitlines()[:4]))
s = io.open(D + 'sources.md', encoding='utf-8').read()
out.append('sources アドレスの形 %d・URL %d' % (len(re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', s)), len(re.findall(r'https?://', s))))
out.append('raw の写しの残り %s' % glob.glob(D + 'raw_*'))
io.open(D + 'chk.txt', 'w', encoding='utf-8').write('\n'.join(out))
