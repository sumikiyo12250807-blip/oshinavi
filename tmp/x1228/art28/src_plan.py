# -*- coding: utf-8 -*-
# 直した文の出典を足す・予定表を今の状態に
import io
D = 'C:/Users/user/oshinavi/tmp/x1228/art28/'
s = io.open(D + 'sources.md', encoding='utf-8').read()
if '2693404' not in s:
    s = s.replace('3/11 の舞台挨拶\n', '東京の貸切公演の舞台挨拶\nhttps://t.pia.jp/pia/ticketInformation.do?lotRlsCd=35513\nhttps://t.pia.jp/pia/ticketInformation.do?lotRlsCd=35515\n3/11 の舞台挨拶\n')
    s = s.replace('ぴあの宮城・秋田・石川の一般発売\n', 'イープラスの静岡・秋田・石川の一般発売\nhttps://eplus.jp/sf/detail/0349910003-P0030033P021001\nhttps://eplus.jp/sf/detail/0349910003-P0030032P021001\nhttps://eplus.jp/sf/detail/0349910003-P0030031P021001\nぴあの静岡・宮城・秋田・石川の一般発売\nhttps://t.pia.jp/pia/event/event.do?eventCd=2693404\n')
    io.open(D + 'sources.md', 'w', encoding='utf-8').write(s)
p = 'C:/Users/user/oshinavi/plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
k = '（書き手の係が動作中・もう一度出さない）▶ 独立の確かめ（fc_brief.md）→ 直し →'; assert t.count(k) == 1
t = t.replace(k, '（本文できた・独立の確かめ済み 🔴2 を直した）▶ 直した文の確かめ直し（ファンクラブの係の手が空いてから）→')
k = '❓歌と字幕のタイミングと OK 待ち'; assert t.count(k) == 1
t = t.replace(k, '❓歌と字幕のタイミングと OK 待ち（✅仕上げの2本も書き出して 12/28 10:4x に送った・インスタ用 45・46番も置いた・直しが出たら full_0101.py を回し直す）')
k = '- 📖 12/28 今日の記事3本＝'; assert t.count(k) == 1
t = t.replace(k, '- 🎫 12/28 10:37 ファンクラブの見回り＝352組を係2人に出した（tmp/x1228/fc・動作中・もう一度出さない）▶ found_A/B → mk_verify.py → 別の係の読み直し → fc_apply28.py' + nl + '- ✅ 12/28 記事の下調べで見つけた抜けを足した＝M-1 ツアー 静岡 73051・石川 72918・秋田 73601（FANY・イープラス・秋田は3枚を1枚に）／ハンバート ハンバート 42970（イープラス10公演）＝commit 済み・昼の push' + nl + k)
io.open(p, 'w', encoding='utf-8', newline='').write(t); print('ok')
