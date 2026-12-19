# -*- coding: utf-8 -*-
# plan.md の3行目に 20:03 Gmail の見回りの結果を足す（アドレス・個人名は書かない）
import io
p = 'C:/Users/user/oshinavi/plan.md'
raw = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
L = raw.split(nl)
L.insert(2, '- 📮 20:0x Gmail の見回り（2日分）＝新しいお問い合わせ 0（07:03 の回答は朝に読んだ営業）／Amazon アソシエイト＝ボーナス紹介料のキャンペーンの招待（要エントリー・締め切り 1/5・対象 1月・参加は任意）▶ ❓夜に聞く：エントリーするか（押すのはすちこ）／JTB（バリューコマース）＝全パートナーあての画像・著作権の注意（OSHINAVI あての指摘ではない）／返事が要るものなし')
io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L))
print('足した')
