# -*- coding: utf-8 -*-
p = 'C:/Users/user/oshinavi/plan.md'
b = open(p, 'rb').read()
nl = b'\r\n' if b'\r\n' in b[:2000] else b'\n'
L = b.split(nl)
old = '- 🎵📌 **いまの歌詞＝2027/1/1(金)発売まとめ2本**'.encode()
k = [i for i, l in enumerate(L) if l.startswith(old)]
assert len(k) == 1, k
L[k[0]] = L[k[0]].replace('いまの歌詞＝2027/1/1'.encode(), 'ひとつ前の歌詞＝2027/1/1'.encode(), 1)
new = ('- 🎵📌 **いまの歌詞＝2027/1/2(土)発売まとめ2本** tmp/x1229/vid/suno_owarai_0102j.txt・suno_jpop_0102j.txt（作り方 mk_lyrics0102.py --earth --dress）'
       '▶ お笑い「逃げだした書き初め」5組（10時＝見取り図 東京・COWCOW 東京・アイラブ地球 愛知・ワタナベお笑いライブ 東京／11時＝ダイタク 埼玉 先行）'
       '／J-POP・アイドル「おふろに着いた宝船」5組（0時 Dressing 東京／20時 部屋BAND 東京／21時 きのホ。京都ほか・P1QUE 東京・sacra 千葉 先行）'
       '▶ 登録と突き合わせ 食い違い0（lyrics0102_check.txt）・売り場のページも今朝開いて一致（ワタナベだけ ぴあのメンテナンスで未確認＝5:30 のあとに見る）'
       '▶ 読みの出典 readings_check0102.md（きのホ。＝きのぽ・P1QUE＝ピケ）'
       '▶ ジャンルはあたしの案＝お笑い サーフロック・男の人／J-POP ゆるいレゲエ・女の人'
       ' ▶ ❓お話2つの OK 待ち → OK のあと 曲（Suno・聞かずに作る）→ 見本の絵1枚 → OK → 残り（1/1・12/31・12/30 と見せ方を変える）').encode()
L.insert(2, new)
open(p, 'wb').write(nl.join(L))
open('C:/Users/user/oshinavi/tmp/x1229/vid/msg_lyr0102.txt', 'w', encoding='utf-8').write(
    '12/29 朝（commit だけ）：1/2 発売のまとめ2本の歌詞・読みの出典・予定表\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
print('ok', k)
