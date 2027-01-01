# 昼の残りが 17時の決まりで止まった＝夜通しへ渡す（1回だけ回す）
import io, re, collections
r = io.open('tmp/x0101/noon0101_rec_eplus.txt', encoding='utf-8').read()
print(collections.Counter(re.findall(r'\[([a-z]-[^\]]+)\]', r))); print([l for l in r.splitlines() if '集計' in l or 'PASS' in l or 'FAIL' in l][:6])
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '- ✅ 1/1 すちこ「オッケー」＝①今夜の X'; assert s.count(a) == 1 and 'b2haevtt9 おわり' not in s
i = s.index(a)
s = s[:i] + '- 🌙 1/1 18:05 昼の残り b2haevtt9 おわり＝17時の決まりで途中まで（失敗ではない・鍵なし・動いている python なし）▶ **20:17 の夜通しの支度で鎖に足す（0:30 から）**：①e+ の直し＝`python tools/fix_eplus_fails.py tmp/x0101/noon0101_rec_eplus.txt --apply` → compact → 画面の番人 → commit ②`python tools/gate_eplus_tour_shows.py --third` ③ぴあの取りこぼし＝logs/pia_sweep_2027-01-01.md の「ぴあにあって登録に無い（取り直し）」17行（66442・66579 天満天神繁昌亭 など）＋読めなかった2（26959・69233）を heal_stale_deadlines --ids → HEAD比べ → commit（売り切れの印 19枠は付け済み）▶ 🔧 17時の番は道具を「始める前」しか見ない＝e+ の照合が 15:33〜18:05 まで見続けた → 明日の昼の鎖は e+ の照合を 15時までに始められなければ夜中へ回す' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s); print('ok')
