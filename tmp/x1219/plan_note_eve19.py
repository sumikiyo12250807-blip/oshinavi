# -*- coding: utf-8 -*-
# plan.md の3行目に、夜の push と残り3枠の記録・夜に聞くこと（神楽SCOPE）を足す
import io
p = 'C:/Users/user/oshinavi/plan.md'
raw = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
L = raw.split(nl)
add = ('- 12/19 19:45 夜の push（今日2回目）済み＝9f9981bddfc3・公開の最終更新 19:48 を確かめた。'
       'そのあと commit だけ：66573 ノートルダムの鐘 4月の枠＝ぴあシート（eventCd=2646343）予定枚数終了の印／'
       '61860 亀井聖矢＝ぴあ eventCd=2645918 は無効・音楽堂の公式 https://www.yatsugatake.co.jp/ongakudo/concert/11444 に「12/20 10:00 発売」→ e+ https://eplus.jp/kamei-yatsugatake/ の枠（終わり不明の印）。'
       '❓夜に聞く：52382 神楽SCOPE 11/3 Kanadevia Hall＝ぴあ eventCd=2644209 は無効・公式 https://kagrada-familia.net/2027onemantour/ の一般販売はローチケだけ（12/19 10:00〜抽選）＝取り扱わない売り場だけで売っている公演のカードを消すか残すか（今は触っていない）')
L.insert(2, add)
io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L))
print('足した')
